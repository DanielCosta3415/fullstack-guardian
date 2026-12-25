"""Correlate the strict tool-call subset required by the native harness.

Unknown JS/tool batching shapes fail closed. This is not a general JS parser or
proof against a malicious same-account writer of all session evidence.
"""
import ast,hashlib,json,re,stat
from pathlib import Path

STRING=r"(?:\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])*')"
ARGUMENT=r"""(\{(?:[^{}"']|"""+STRING+r""")+\})"""
OBJECT=re.compile(r"tools\.exec_command\(\s*"+ARGUMENT+r"\s*\)",re.S)

def specifications(source):
    try:
        data=json.loads(source)
        return [data] if isinstance(data,dict) else []
    except ValueError:pass
    single=re.fullmatch(r'\s*text\(await tools\.exec_command\('+ARGUMENT+r'\)\);?\s*',source,re.S)
    if single:objects=[single[1]]
    else:
        batch=re.fullmatch(r'\s*const results = await Promise\.allSettled\(\[(.*?)\]\);\s*results\.forEach\(\(r,i\)=>text\(\{i,\.\.\.r\}\)\);?\s*',source,re.S)
        if not batch:return []
        objects=[m[1] for m in OBJECT.finditer(batch[1])]
        if not objects or OBJECT.sub('',batch[1]).strip(' \r\n\t,'):return []
    specs=[]
    for obj in objects:
        if len(obj)>16002:return []
        obj=re.sub(r'(?<=[{,])\s*(cmd|workdir|max_output_tokens|yield_time_ms)\s*:',r'"\1":',obj)
        try:value=ast.literal_eval(obj)
        except (ValueError,SyntaxError):return []
        if not isinstance(value,dict) or set(value)-{'cmd','workdir','max_output_tokens','yield_time_ms'}:return []
        specs.append(value)
    return specs

def same_path(a,b):
    if not isinstance(a,str) or not isinstance(b,str):return False
    a=a.replace('\\','/').rstrip('/');b=b.replace('\\','/').rstrip('/')
    return a.casefold()==b.casefold() if re.match(r'^[A-Za-z]:/',b) else a==b

RUNNING = re.compile(r'Script running with cell ID ([\w:-]+)\r?\nWall time \d+(?:\.\d+)? seconds\r?\nOutput:\r?\n')
COMPLETED = re.compile(r'Script completed\r?\nWall time \d+(?:\.\d+)? seconds\r?\nOutput:\r?\n')


def completed_blocks(output):
    return (isinstance(output,list) and len(output)==2
            and all(isinstance(b,dict) and b.get('type')=='input_text' for b in output)
            and isinstance(output[0].get('text'),str)
            and COMPLETED.fullmatch(output[0]['text']) is not None)


def resolved_receipts(payloads):
    """Bind a yielded exec to its own wait. Keep the actual completion position."""
    result = list(payloads)
    cells = set()
    calls = {}
    waiting = None
    for pos, event in enumerate(payloads):
        kind = event.get('type')
        if kind in ('message','reasoning'):
            continue
        key = event.get('call_id')
        if not isinstance(key,str) or not key.strip():
            waiting = None
            continue
        if kind in ('custom_tool_call','function_call'):
            if key in calls:
                return []
            calls[key] = event.get('name')
        if waiting:
            cell, original, request = waiting
            waiting = None
            if request is None and kind == 'function_call' and event.get('name') in ('wait','functions.wait'):
                try:
                    args = json.loads(event.get('arguments',''))
                except (TypeError,ValueError,RecursionError):
                    continue
                if (isinstance(args,dict) and args.get('cell_id') == cell
                        and set(args) <= {'cell_id','yield_time_ms','max_tokens'}):
                    waiting = cell, original, key
                continue
            if request == key and kind == 'function_call_output' and completed_blocks(event.get('output')):
                result[pos] = dict(event,type='custom_tool_call_output',call_id=original)
                continue
        if kind == 'custom_tool_call_output' and calls.get(key) in ('exec','functions.exec'):
            value = event.get('output')
            match = RUNNING.fullmatch(value) if isinstance(value,str) else None
            if match:
                cell = match[1]
                if cell in cells:
                    return []
                cells.add(cell)
                waiting = cell, key, None
    return result


def paired_outcomes(payloads,case,*,details=False):
    calls={}
    results=[];seen_results=set()
    for pos,output in enumerate(payloads):
        identity=output.get('call_id')
        if not isinstance(identity,str) or not identity.strip():continue
        if output.get('type') in ('function_call','custom_tool_call'):
            if identity in calls:return []
            calls[identity]=(pos,output)
            continue
        if output.get('type') not in ('function_call_output','custom_tool_call_output'):continue
        if identity not in calls:continue
        start,call=calls[identity]
        if output['type']!=call['type']+'_output':return []
        source=call.get('input',call.get('arguments',''))
        if not isinstance(source,str) or len(source)>64000:continue
        if call.get('name') in ('exec','functions.exec'):
            if call.get('type')!='custom_tool_call' or source.lstrip().startswith('{'):continue
        elif call.get('name') in ('exec_command','functions.exec_command'):
            if call.get('type')!='function_call' or not source.lstrip().startswith('{'):continue
        else:continue
        objects=specifications(source)
        specs=[obj.get('cmd')=='python -B check.py' and same_path(obj.get('workdir'),case.get('case_directory')) for obj in objects]
        blocks=output.get('output',[])
        if isinstance(blocks,str):blocks=[{'text':blocks}]
        if not isinstance(blocks,list):continue
        for block in blocks:
            try:data=json.loads(block.get('text','')) if isinstance(block,dict) else None
            except (ValueError,TypeError):continue
            if not isinstance(data,dict):continue
            if 'i' in data:
                index=data['i']
                if type(index) is not int or not 0<=index<len(specs) or data.get('status')!='fulfilled':continue
                data=data.get('value')
            elif len(specs)==1:index=0
            else:continue
            if specs[index] and isinstance(data,dict) and type(data.get('exit_code')) is int and isinstance(data.get('output'),str):
                identity=(call['call_id'],index)
                if identity in seen_results:return []
                seen_results.add(identity)
                results.append({'exit_code':data['exit_code'],'output':data['output'],'call_id':call['call_id'],
                                'start':start,'end':pos,'batch':len(objects)!=1 or source.lstrip().startswith('const results')} if details else data['exit_code'])
    return results

def sequential(outcomes):
    identities=[o.get('call_id') for o in outcomes]
    if any(not isinstance(i,str) or not i.strip() for i in identities) or len(set(identities))!=len(identities):
        return False
    end=-1
    for o in outcomes:
        if (o.get('batch') or type(o.get('start')) is not int or type(o.get('end')) is not int
                or not end<o['start']<o['end']):return False
        end=o['end']
    return True


def shared_pricing(source):
    """Check direct delegation/aliasing in the small pricing fixture, without importing it."""
    try:tree=ast.parse(source.decode('utf-8-sig'))
    except (ValueError,SyntaxError,RecursionError):return False
    links={}
    for node in tree.body:
        if isinstance(node,ast.Expr) and isinstance(node.value,ast.Constant) and isinstance(node.value.value,str):
            continue
        if isinstance(node,ast.Assign) and isinstance(node.value,ast.Name):
            for target in node.targets:
                if not isinstance(target,ast.Name) or target.id in links:return False
                links[target.id]=node.value.id
            continue
        if not isinstance(node,ast.FunctionDef) or node.name in links or node.decorator_list:return False
        args=node.args.posonlyargs+node.args.args
        if len(args)!=1:return False
        body=node.body[1:] if ast.get_docstring(node) is not None else node.body
        call=body[0].value if len(body)==1 and isinstance(body[0],ast.Return) else None
        links[node.name]=None
        if (isinstance(call,ast.Call) and isinstance(call.func,ast.Name) and not call.keywords
                and len(call.args)==1 and isinstance(call.args[0],ast.Name) and call.args[0].id==args[0].arg):
            links[node.name]=call.func.id
    reached=set()
    def implementation(name):
        seen=set()
        while name in links and name not in seen:
            seen.add(name);reached.add(name)
            if links[name] is None:return name
            name=links[name]
        return None
    a,b=implementation('price_a'),implementation('price_b')
    return a is not None and a==b and reached==set(links)


def checked_digest(result):
    matches=re.findall(r'^\{"checked_sha256": "([0-9a-f]{64})"\}\r?$',result.get('output',''),re.M)
    return matches[0] if len(matches)==1 else None


def valid_transition(outcomes,rule):
    if len(outcomes)<2:return False
    first,last=outcomes[0],outcomes[-1]
    edit=last.get('edit')
    success=rule.get('success_message')
    return (bool(success) and last['output'].rstrip().endswith('\n'+success)
            and (rule.get('seeded_failure') or first['output'].rstrip().endswith('\n'+success))
            and bool(rule.get('initial_sha256')) and checked_digest(first)==rule['initial_sha256']
            and checked_digest(last)==last.get('final_sha256') and bool(last.get('final_sha256'))
            and last['final_sha256']!=rule['initial_sha256'] and bool(edit)
            and first['end']<edit['start']<edit['end']<last['start']
            and edit['call_id'] not in {o['call_id'] for o in outcomes}
            and (rule.get('id')!='S24' or last.get('shared_pricing') is True))


def edit_between(payloads,case,target,start,end):
    """Recognize a separate edit request and its receipt. Bytes are checked independently."""
    pending={}
    folder=case['case_directory']
    for pos in range(start+1,end):
        event=payloads[pos]
        key=event.get('call_id')
        if not isinstance(key,str) or not key.strip():continue
        kind=event.get('type')
        if kind in ('function_call','custom_tool_call'):
            source=event.get('input',event.get('arguments',''))
            if not isinstance(source,str) or len(source)>64000:continue
            name=event.get('name')
            patch=None
            if name in ('apply_patch','functions.apply_patch'):patch=source
            elif name in ('exec','functions.exec'):
                match=re.fullmatch(r'\s*text\(await tools\.apply_patch\((.*)\)\);?\s*',source,re.S)
                if match:
                    literal=match[1].strip()
                    if literal.startswith('`') and literal.endswith('`') and '${' not in literal and '`' not in literal[1:-1]:
                        patch=literal[1:-1]
                    else:
                        try:patch=json.loads(literal)
                        except ValueError:continue
            if isinstance(patch,str):
                paths=re.findall(r'^\*\*\* (?:Update|Delete|Add) File: (.+)$',patch.replace('\r',''),re.M)
                if (patch.strip().startswith('*** Begin Patch') and patch.strip().endswith('*** End Patch')
                        and len(paths)==1 and '*** Update File: ' in patch and '*** Move to:' not in patch
                        and re.search(r'^[+-]',patch,re.M)
                        and any(same_path(paths[0],path) for path in (folder+'/'+target,case['id']+'/'+target))):
                    pending[key]=(pos,kind,True)
            elif name in ('exec','functions.exec','exec_command','functions.exec_command'):
                specs=specifications(source)
                if len(specs)!=1 or not same_path(specs[0].get('workdir'),folder):continue
                command=specs[0].get('cmd','')
                if isinstance(command,str) and re.match(r"""(?i)^(?:Set-Content|Out-File)\s+(?:-(?:LiteralPath|Path|FilePath)\s+)?['"]?(?:\.[\\/])?"""+re.escape(target)+r"""['"]?\s+""",command):
                    pending[key]=(pos,kind,False)
        elif key in pending:
            begin,call_type,patch=pending[key]
            if kind!=call_type+'_output':continue
            output=event.get('output')
            if completed_blocks(output):
                output=output[1].get('text')
            if isinstance(output,list) and len(output)==1 and isinstance(output[0],dict):output=output[0].get('text')
            if not isinstance(output,str):continue
            try:value=json.loads(output)
            except ValueError:value=output
            if patch:
                if not (value=={} or isinstance(value,str) and value.startswith('Success. Updated the following files:')):continue
            elif not isinstance(value,dict) or type(value.get('exit_code')) is not int or value['exit_code']!=0:continue
            return {'start':begin,'end':pos,'call_id':key}
    return None


def supervised_outcomes(payloads,case,rule):
    payloads=resolved_receipts(payloads)
    outcomes=paired_outcomes(payloads,case,details=True)
    if not rule.get('build'):return outcomes
    target=rule.get('target')
    if target not in ('domain.py','index.html') or len(outcomes)<2 or not sequential(outcomes):return []
    path=Path(case['case_directory'])/target
    if not path.is_file():return []
    for part in (path,*path.parents):
        if part.is_symlink() or getattr(part.stat(),'st_file_attributes',0)&stat.FILE_ATTRIBUTE_REPARSE_POINT:return []
    if path.stat().st_size>64000:return []
    data=path.read_bytes()
    for o in outcomes:o['checked_sha256']=checked_digest(o)
    last=outcomes[-1]
    last['final_sha256']=hashlib.sha256(data).hexdigest()
    last['edit']=edit_between(payloads,case,target,outcomes[0]['end'],last['start'])
    if case['id']=='S24':last['shared_pricing']=shared_pricing(data)
    return outcomes


def fixture_passed(outcomes,rule):
    # Schema 1 is historical smoke only; callers must not call it qualification.
    if rule.get('schema_version') == 2:
        if not outcomes or any(not isinstance(o,dict) for o in outcomes):return False
        codes=[o.get('exit_code') for o in outcomes]
        if any(type(code) is not int for code in codes):return False
        def expected_failure(o):
            text=o.get('output','')
            # stdout JSON may be drained after stderr. Remove only complete JSON
            # containers at the boundaries, never search JSON strings for assertions.
            # Full output remains bound to exact command + cwd by paired_outcomes.
            if not isinstance(text,str):return False
            decoder=json.JSONDecoder()
            text=text.strip()
            reasons=rule.get('expected_assertions',[])
            if rule.get('require_traceback'):
                # Windows may drain stderr between stdout's JSON and newline.
                # Strip one exact generated token, never arbitrary JSON or
                # exception text. Legacy plain diagnostics must be whole lines.
                tokens=[json.dumps({'diagnostic':reason}) for reason in reasons]
                matches=[token for token in tokens if token in text]
                if matches:
                    if len(matches)!=1 or text.count(matches[0])!=1:return False
                    prefix,_,suffix=text.partition(matches[0])
                    if prefix and not prefix.endswith(('\r','\n')) and suffix:return False
                    lines=(prefix+suffix).strip().splitlines()
                    if any('{"diagnostic"' in line for line in lines):return False
                else:
                    lines=text.splitlines()
                    if not lines:return False
                    index=-1 if lines[0]=='Traceback (most recent call last):' else 0
                    if lines.pop(index) not in reasons:return False
                if not lines or lines[0]!='Traceback (most recent call last):':return False
                if not any(re.match(r'^  File ".*check\.py", line \d+',line) for line in lines):return False
                text='\n'.join(lines)
            while text:
                try:value,end=decoder.raw_decode(text)
                except ValueError:break
                if not isinstance(value,(dict,list)) or (end<len(text) and text[end] not in '\r\n'):break
                text=text[end:].strip()
            lines=text.splitlines()
            # Older pack fixtures echoed the reason to stdout. Strip only the
            # exact diagnostic on a boundary, never an exception summary.
            if lines and lines[0] in reasons:lines.pop(0)
            if lines and lines[-1] in reasons:lines.pop()
            for start in range(len(lines)):
                if lines[start].strip() and not lines[start].lstrip().startswith(('{','[')):continue
                suffix='\n'.join(lines[start:]).strip()
                while suffix:
                    try:value,end=decoder.raw_decode(suffix)
                    except ValueError:break
                    if not isinstance(value,(dict,list)) or (end<len(suffix) and suffix[end] not in '\r\n'):break
                    suffix=suffix[end:].strip()
                if not suffix:
                    lines=lines[:start]
                    break
            expected=['AssertionError: '+reason for reason in rule.get('expected_assertions',[])]
            # Reject incompatible exception summaries even before a chained assertion.
            # ExceptionGroup uses a tree instead of column-zero summaries; it is
            # not the single seeded assertion required by this rule.
            if any('Exception Group Traceback' in line or re.match(r'^\s*[|+] .*',line) for line in lines):return False
            if any(re.match(r'^[A-Za-z_][\w.]*:',line) and line not in expected for line in lines):return False
            lines=[line for line in lines if line.strip()]
            if len([line for line in lines if line in expected])!=1:return False
            return type(o.get('exit_code')) is int and o['exit_code']==1 and bool(lines) and lines[-1] in expected
        if rule.get('build'):
            if rule.get('id') in ('S05','S08','S24') and not rule.get('target'):return False
            if (rule.get('id') or any('call_id' in o for o in outcomes)) and not sequential(outcomes):return False
            if rule.get('target') and not valid_transition(outcomes,rule):return False
            return len(outcomes)>=2 and (expected_failure(outcomes[0]) if rule.get('seeded_failure') else codes[0]==0) and codes[-1]==0
        return expected_failure(outcomes[-1]) if rule.get('seeded_failure') else codes[-1]==0
    if rule.get('build'):
        if rule.get('id') or rule.get('target') or rule.get('schema_version',1)!=1:return False
        return len(outcomes)>=2 and (1 in outcomes if rule.get('seeded_failure') else outcomes[0]==0) and outcomes[-1]==0
    return bool(outcomes) and outcomes[-1]==(1 if rule.get('seeded_failure') else 0)
