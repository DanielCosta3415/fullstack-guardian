#!/usr/bin/env python3
"""Guardian System: safe static discovery, heuristic routing, audit schemas and validation. Standard library only."""
import argparse, json, os, re, sys, tomllib, unicodedata, stat
from collections import Counter
from pathlib import Path
from datetime import datetime,timezone
try:
    from .guardian_intent import DOMAINS, RISK, interpret_candidates
except ImportError:
    try:
        from tools.guardian_intent import DOMAINS, RISK, interpret_candidates
    except ImportError:
        from guardian_intent import DOMAINS, RISK, interpret_candidates
ROOT=Path(__file__).resolve().parent.parent
SCAN_LIMIT = 8000
IGNORE={'.git','node_modules','bin','obj','dist','build','.next','.venv','venv','__pycache__','.terraform','coverage','target','.gradle','.idea','.vs','.guardian'}

def load(s):return json.loads((ROOT/'core'/s).read_text(encoding='utf-8'))
def norm(s):return ''.join(c for c in unicodedata.normalize('NFKD',s.lower()) if not unicodedata.combining(c))

def is_link_or_reparse(path):
    info=Path(path).lstat()
    return stat.S_ISLNK(info.st_mode) or bool(getattr(info,'st_file_attributes',0)&getattr(stat,'FILE_ATTRIBUTE_REPARSE_POINT',0x400))

def inspect_project(path):
    root=Path(path).expanduser().resolve()
    if not root.is_dir():raise ValueError('Diretório de projeto inválido')
    names=[]; truncated=False
    for base,dirs,files in os.walk(root,followlinks=False):
        dirs[:]=[d for d in sorted(dirs) if d not in IGNORE and d != '.guardian-state' and not is_link_or_reparse(Path(base)/d)]
        for file in sorted(files):
            p=Path(base)/file
            if is_link_or_reparse(p) or re.search(r'(^\.env|secret|credential|private.?key|\.pem$|\.pfx$|\.key$)',file,re.I):continue
            if len(names)>=SCAN_LIMIT:truncated=True;break
            names.append(p.relative_to(root).as_posix())
        if truncated:break
    # Repository responsibilities are distinct from product-stack evidence.
    # A .NET fixture used to test a Python scanner is not a .NET product.
    def responsibility(name):
        parts=name.lower().split('/')
        if parts[0]=='work':return 'generated'
        if any(p in ('fixtures','fixture','testdata','__fixtures__') or p.endswith('-fixtures') for p in parts[:-1]):return 'fixtures'
        if any(p in ('examples','example','samples','sample','demos','demo') for p in parts[:-1]):return 'examples'
        if any(p in ('generated','__generated__') for p in parts[:-1]) or parts[-1].endswith(('.generated.py','.generated.ts','.g.cs')):return 'generated'
        if any(p in ('tests','test','__tests__','specs') for p in parts[:-1]) or parts[-1].startswith('test_') or re.search(r'\.(?:test|spec)\.[^.]+$',parts[-1]):return 'tests'
        if parts[0] in ('docs','documentation'):return 'documentation'
        return 'product'
    categories=Counter()
    evidence={}
    tags=set()
    for name in names:
        kind=responsibility(name)
        categories[kind]+=1
        if kind in ('tests','fixtures'):
            evidence.setdefault('Test artifacts',[]).append(name)
            tags.add('tests')
        if kind!='product':continue
        path=name.lower()
        file=path.rsplit('/',1)[-1]
        for label,tag,exact,suffixes in STACK_MARKERS:
            if file in exact or file.endswith(suffixes):
                evidence.setdefault(label,[]).append(name)
                tags.add(tag)
        for label,tag,pattern in PATH_MARKERS:
            if pattern.fullmatch(path):
                evidence.setdefault(label,[]).append(name)
                tags.add(tag)
    tech=list(evidence)
    score=int('api' in tags)+int('data' in tags)+2*int('distributed' in tags)+int('cloud' in tags)+int({'backend','frontend'}<=tags)+int(len({'ci','cloud','container','distributed'}&tags)>=3)
    level='simple' if score<=1 else 'intermediate' if score<=4 else 'robust'
    return {'project':str(root),'files_scanned':len(names),'truncated':truncated,'technologies':tech,'tags':sorted(tags),
        'architecture_as_is_heuristic':{'level':level,'score':score,'confidence':'low','warning':'Inferência por nomes de arquivos, não é uma auditoria real.',
            'inventory_responsibilities':{key:categories[key] for key in ('product','tests','fixtures','examples','generated','documentation')},
            'technology_evidence':evidence,'scan_limit':SCAN_LIMIT,
            'stack_signal_scope':'product filenames only; tests, fixtures, examples, generated and documentation excluded',
            'excluded_stack_signals':sorted({Path(n).suffix.lower() for n in names if responsibility(n)!='product' and Path(n).suffix.lower() in ('.py','.csproj','.sln','.tsx','.jsx','.vue','.razor','.tf')})},
        'criticality':'unknown','architecture_to_be':'requires requirements and runtime evidence',
        'unknowns':['demanda/carga','impacto de falhas','RTO/RPO/SLO','regulação','ambiente real','ameaças','orçamento e equipe']}

# Exact basenames or terminal extensions only. Keep original relative paths
# for review, never read repository payloads to infer a technology.
STACK_MARKERS = (
    ('.NET / C#','backend',{'global.json'},('.csproj','.sln')),
    ('Node.js ecosystem','frontend',{'package.json','pnpm-lock.yaml','yarn.lock'},()),
    ('JSX/React compatible','frontend',{'vite.config.ts','next.config.js'},('.tsx','.jsx')),
    ('Razor / ASP.NET UI','frontend',set(),('.razor','.cshtml')),
    ('Angular','frontend',{'angular.json'},()),
    ('Vue','frontend',set(),('.vue',)),
    ('Python','backend',{'pyproject.toml','requirements.txt'},('.py',)),
    ('JVM','backend',{'pom.xml','build.gradle'},()),
    ('Go','backend',{'go.mod'},()),
    ('Container compose','container',{'docker-compose.yml','compose.yaml','compose.yml'},()),
    ('Docker','container',{'dockerfile'},()),
    ('Terraform','cloud',set(),('.tf',)),
)
PATH_MARKERS = (
    ('CI/CD','ci',re.compile(r'(?:.*/)?(?:\.github/workflows/[^/]+\.ya?ml|\.gitlab-ci\.yml|jenkinsfile)')),
    ('API contracts','api',re.compile(r'(?:.*/)?(?:openapi|swagger)\.(?:ya?ml|json)')),
    ('Data markers','data',re.compile(r'(?:.*/)?(?:[^/]+\.sql(?:ite)?|[^/]*dbcontext\.cs|migrations?/[^/]+\.(?:cs|py|js|ts))')),
    ('Distributed markers','distributed',re.compile(r'(?:.*/)?(?:chart\.yaml|(?:k8s|kubernetes|helm)/.+\.ya?ml|(?:rabbitmq|kafka|servicebus)\.(?:ya?ml|json|conf))')),
)

TRIGGERS={
'finance':'pagamento|transferencia|pix|saldo|faturamento|cobranca|cartao|financial|payment|bank|dinheiro|account balance|money transfer|invoice|billing|charge|transaction',
'security':'seguranca|security|vulnerab|autentic|autoriz|oauth|oidc|jwt|token|segredo|secrets|privacidade|lgpd|xss|csrf|authentication|authorization|privacy|ssrf',
'data':'dados|database|banco de dados|sql|mongo|migration|migracao|transacao|integridade|persistencia|transaction|integrity|persistence',
'concurrency':'concorrencia|simultane|race condition|idempoten|fila|event|queue|retry|duplicad|concurren|duplicate|retries',
'release':'deploy|implant|producao|production|release|go live|rollout',
'destructive':'apagar|excluir|deletar|drop table|wipe|destruir|rotacionar senha|delete|truncate',
'frontend':'frontend|front-end|interface|pagina|tela|formulario|react|vue|angular|css|html|layout|ux|acessibil|wcag',
'backend':'backend|back-end|api|endpoint|controller|servico|service|microservico|.net|asp.net|c#',
'architecture':'arquitetura|architect|microservic|monolito|solucao|escalabilidade|distribuid',
'audit':'auditar|auditoria|audit|review|revisar|validar completamente|production readiness',
'ai':'llm|rag|modelo de ia|ia generativa|ai feature|chatbot|prompt injection'}

SKILLS={'audit':'fullstack-audit','release':'production-readiness','security':'security-review','frontend':'frontend-assurance','backend':'backend-assurance','architecture':'architecture-assessment'}

def _triggered(pattern,text):
    # Prefixes still permit Portuguese inflections, but embedded substrings
    # such as reproducao/production do not create a release obligation.
    return any(re.search(r'(?<!\w)'+re.escape(token)+(r'\b' if token=='pix' else ''),text) for token in pattern.split('|'))

READINESS = re.compile(
    r'\b(?:production[ -]readiness|readiness for production|prontidao (?:para|de) (?:a )?producao|'
    r'(?:avaliar|verificar|revisar|assess|review|check) (?:a )?(?:prontidao|readiness))\b')
RELEASE_EXCLUSION = re.compile(
    # Portuguese "no" means "in the" before a deployment described by
    # a Portuguese prepositional phrase. Keep English "no deploy" local.
    r"\b(?:no(?!\s+(?:deploy(?:ment)?|release)\s+(?:em|para|d[ao]s?|de|n[ao]s?)\b)"
    r"|without|sem|do not|don['’]?t|nao(?: faca| fazer| realizar)?)\s+"
    r"(?:(?:o|a|any)\s+)?(?:release|deploy(?:ment|ing)?|implant\w*|production|producao)"
    r"(?:\s+(?:or|and|e|ou|nem)\s+(?:release|deploy(?:ment)?|production|producao))?"
    r"(?:\s+(?:to|em|para)\s+(?:production|producao))?(?:\s+actions)?\b")
CLICK_EVENT = re.compile(r'\b(?:eventos?\s+(?:de\s+)?cliques?|click\s+events?|events?\s+(?:on\s+)?click)\b')

def route(prompt,inventory=None,mode='auto',stage=None,eligible_profiles=None,available_roles=None,intent_contract=None,
          *,codex_home=None,capabilities=None):
    if not prompt.strip():raise ValueError('Prompt vazio')
    text=norm(prompt);hit={k:_triggered(v,text) for k,v in TRIGGERS.items()}
    # Remove narrowly scoped explicit exclusions from release candidate selection.
    # Destructive/security/financial risk is deliberately never suppressed by this.
    assessment_text=re.sub(
        r"\b(?:nao|sem|do not|don['’]?t|without|no)\s+"
        r"(?:(?:avali\w*|verific\w*|revis\w*|assess\w*|review\w*|check\w*)\s+)?"
        r"(?:(?:a|the)\s+)?(?:production[ -]readiness|readiness(?: for production)?|"
        r"prontidao(?: (?:para|de) (?:a )?producao)?)\b",' ',text)
    release_text=RELEASE_EXCLUSION.sub(' ',assessment_text)
    readiness=bool(READINESS.search(assessment_text))
    hit['release']=readiness or _triggered(TRIGGERS['release'],release_text)
    hit['audit'] |= readiness
    event_text=text
    if CLICK_EVENT.search(text):
        hit['frontend']=True
        event_text=re.sub(r'\b(?:sem|without|no)\s+(?:a\s+)?(?:filas?|queues?)\b',' ',CLICK_EVENT.sub(' ',text))
        hit['concurrency']=_triggered(TRIGGERS['concurrency'],event_text)
    mode=('AUDIT' if hit['audit'] else 'BUILD') if mode=='auto' else mode.upper()
    if mode not in ('AUDIT','BUILD','REMEDIATE','EXPLORE'):raise ValueError('Modo inválido')
    critical=hit['destructive'] and (hit['release'] or hit['finance'])
    high=any(hit[x] for x in ('finance','security','concurrency','destructive'))
    risk='critical' if critical else 'high' if high else 'medium' if any(hit[x] for x in ('release','data','architecture')) else 'low'
    interpretation=interpret_candidates(prompt, intent_contract)
    risk=RISK[max(RISK.index(risk),RISK.index(interpretation['minimum_risk']))]
    selected={}
    def add(ids,reason):
        for id in ids.split():selected.setdefault(id,[]).append(reason)
    rules=[('finance','S08 S10 S11 S14 S18','Operações financeiras'),('security','S13 S14','Segurança'),
      ('concurrency','S10 S11 S18','Concorrência e idempotência'),('data','S11 S18','Dados/transações'),
      ('frontend','S05 S17','Front-End'),('backend','S08 S18','Back-End'),('architecture','S03 S02','Arquitetura/requisitos'),
      ('release','S20 S23','Release/confiabilidade'),('ai','S26','IA incorporada ao produto')]
    for tag,ids,reason in rules:
        if hit[tag]:add(ids,reason)
    for domain in interpretation['candidate_domains']:
        add(' '.join(DOMAINS[domain]),'Obligation candidate: '+domain+'; primary must confirm relevance')
    if 'escalabilidade' in text or 'latencia' in text or 'performance' in text or 'carga' in text:add('S19','Desempenho/capacidade')
    if any(w in text for w in ('observabil','logs','trace','tracing','monitoramento','alerta','incidente')):add('S21','Observabilidade e resposta a incidentes')
    if any(w in text for w in ('indisponibil','falha operacional','incidente de producao','recuperacao de desastre')):add('S20','SRE, disponibilidade e recuperação')
    if any(w in text for w in ('teste','test','qualidade','cobertura')):add('S16','Estratégia de qualidade')
    if any(w in text for w in ('teste de integracao','testes de integracao','api contract','xunit','contrato de api')):add('S18','Testes de integração/API')
    reg=load('agents.json');entries={a['id']:a for a in reg['agents']}
    matches=[]
    for a in reg['agents']:
        if a['id'] in ('A00','G01','G02'):continue
        keyword_text={'S10':event_text,'S23':release_text}.get(a['id'],text)
        n=sum(norm(k) in keyword_text for k in a['keywords'] if len(norm(k))>2)
        if n>=2:matches.append((n,a['id']))
    for _,id in sorted(matches,key=lambda it:(-it[0],it[1]))[:3]:add(id,'Especialidade fortemente relacionada ao pedido')
    tags=set(inventory.get('tags',[])) if inventory else set()
    phase_responsibility=[]
    if stage is not None:
        phases=load('lifecycle-v1.json')['phases']
        phase=next((p for p in phases if p['id']==stage),None)
        if phase is None:raise ValueError('Invalid lifecycle stage')
        # An explicit lifecycle phase supplies an accountable lead for ambiguous
        # requests. It does not justify delegating every specialist in that phase.
        if not selected:
            lead=next((aid for aid in phase['responsible'] if aid not in ('G01','G02')),None)
            if lead:add(lead,'Lifecycle lead: '+stage+'; narrow scope during primary triage')
        for aid in phase['responsible']:
            if aid in ('G01','G02'):add(aid,'Required lifecycle review: '+stage)
    if not selected:
        add('S05' if 'frontend' in tags and 'backend' not in tags else 'S08' if 'backend' in tags and 'frontend' not in tags else 'S02','Triagem inicial; escopo não inequívoco')
    if mode=='AUDIT':
        add('S16 G01','Auditoria e revisão independente')
        if 'frontend' in tags:add('S04 S06','Camada Front-End identificada')
        if 'backend' in tags:add('S08 S18','Camada Back-End identificada')
        if 'cloud' in tags or 'container' in tags:add('S22','Infraestrutura identificada')
        if 'ci' in tags:add('S23','CI detectada')
    policy=load('coordination-policy-v1.json')
    matrix=policy.get('gate_matrix',{})
    if policy.get('schema_version')!=1 or matrix.get('high')!=['G01'] or matrix.get('critical')!=['G01'] or matrix.get('delivery')!=['G02']:
        raise ValueError('Coordination gate matrix invalid; required reviews cannot be waived')
    for gate_id in matrix.get(risk,[]):add(gate_id,'Revisão independente obrigatória por risco')
    if hit['release'] or critical:add('G02','Prontidão de produção')
    for gate_id in matrix.get(stage,[]):add(gate_id,'Gate obrigatório da etapa '+str(stage))
    # Discovery is investigation, never implicit implementation. Optional packs
    # only join with registry state AND the caller's actual native role inventory.
    if codex_home is not None or capabilities is not None:
        if eligible_profiles is not None:raise ValueError('Cannot combine pack observations with supplied profiles')
        try:
            from .guardian_catalog import eligible_pack_profiles
        except ImportError:
            try:from tools.guardian_catalog import eligible_pack_profiles
            except ImportError:from guardian_catalog import eligible_pack_profiles
        eligibility=eligible_pack_profiles(ROOT,codex_home,available_roles,capabilities)
        eligible_profiles=eligibility['profiles']
    availability={
        'mode':'catalog_only',
        'native_verified':False,
        'notice':'Catalog candidates do not establish availability. Optional suggestions require managed installation, enabled configuration, matching client observations and current declared roles. Confirm all roles in the live session.',
        'plan_command':'python tools/guardian_platform.py plan --prompt "<summary>" --codex-home "<home>" --roles-file roles.json --capabilities capabilities.json',
    }
    excluded_profiles=[]
    pack_entries={}
    for profile in eligible_profiles or []:
        if not isinstance(profile,dict): raise ValueError('Invalid eligible profile record')
        name=profile.get('name'); pid=profile.get('id')
        if not all(profile.get(key) is True for key in ('installed','enabled','compatible')) or name not in set(available_roles or []):
            excluded_profiles.append({'name':name,'reason':'installation/enabled/compatibility/native-role evidence incomplete'})
            continue
        keywords=profile.get('keywords',[])
        if not isinstance(keywords,list) or any(not isinstance(k,str) for k in keywords):raise ValueError('Invalid specialist keywords')
        if not isinstance(pid,str) or pid in entries or name in {e['name'] for e in entries.values()}:
            raise ValueError('Optional identity collision')
        availability['mode']='eligible_candidates'
        if any(norm(k) in text for k in keywords if len(k)>2 or norm(k)=='c#'):
            pack_entries[pid]={'name':name}
            add(pid,'Optional pack candidate matches caller-declared roles and eligibility inputs. Native availability requires confirmation.')
    entries.update(pack_entries)
    if pack_entries:
        # A proven relevant optional role replaces only the generic uncertainty
        # placeholder, never mandatory risk coverage or independent reviewers.
        for aid in list(selected):
            if aid not in pack_entries and all(reason.startswith('Triagem inicial') for reason in selected[aid]):
                del selected[aid]
    triage_required=False
    if mode=='EXPLORE':
        selected={k:v for k,v in selected.items() if k not in ('S18','S17') or risk in ('high','critical')}
        if not set(selected)-{'G01','G02'}:
            lead=next((aid for aid in phase['responsible'] if aid not in ('G01','G02')), 'S02') if stage else 'S02'
            add(lead,'Read-only triage: exploration filters removed all workers. Clarify the obligation before implementation.')
            triage_required=True
    if stage is not None:
        for aid in phase['responsible']:
            phase_responsibility.append({'agent_id':aid,'disposition':'selected' if aid in selected else 'not_delegated',
                'reason':'; '.join(selected[aid]) if aid in selected else 'No matching obligation for '+aid+' among current domains ['+', '.join(interpretation['candidate_domains'])+']; primary must confirm this scope-based non-delegation before execution.',
                'basis':interpretation['candidate_domains'], 'requires_primary_confirmation':aid not in selected})
    for obligation in interpretation['obligation_coverage']:
        obligation['selected_agents']=[aid for aid in obligation['candidate_agents'] if aid in selected]
        obligation['unselected_agents']=[aid for aid in obligation['candidate_agents'] if aid not in selected]
        obligation['disposition']='candidate_covered' if obligation['selected_agents'] else 'requires_primary_resolution'
        if not obligation['selected_agents']:
            triage_required=True
    priority={'G02':98,'G01':97,'S13':90,'S14':90,'S10':88,'S11':87,'S18':85,'S03':80,'S20':79,'S23':78,'S16':77,'S08':70,'S05':70}
    ranked=sorted(selected,key=lambda a:(-priority.get(a,50),a))
    limit=8 if mode=='AUDIT' else 6 if risk in ('high','critical') else 4
    workers=[id for id in ranked if id not in ('G01','G02')]
    phase_name={'AUDIT':'domain_audit','EXPLORE':'read_only_exploration'}.get(mode,'investigation_and_implementation')
    phases=[{'phase':phase_name,'agents':workers[i:i+limit]} for i in range(0,len(workers),limit)]
    if 'G01' in ranked:phases.append({'phase':'independent_review','agents':['G01']})
    if 'G02' in ranked:phases.append({'phase':'production_readiness_gate','agents':['G02']})
    skills=['guardian-routing']+(['fullstack-audit'] if mode=='AUDIT' else [])+[s for k,s in SKILLS.items() if k!='audit' and hit.get(k)]
    if hit['finance'] and 'security-review' not in skills:skills.append('security-review')
    approvals=[]
    if hit['release']:approvals.append('Deploy em produção depende de autorização externa real; nenhuma permissão é elevada aqui.')
    if hit['destructive']:approvals.append('Operações irreversíveis exigem autorização, backup e plano de restauração.')
    if hit['finance']:approvals.append('Exigir testes das invariantes de negócio e decisão humana para riscos materiais.')
    return {'mode':mode,'risk':risk,'architecture_as_is_guess':inventory['architecture_as_is_heuristic'] if inventory else 'unknown',
      'architecture_to_be':'undetermined; needs requirements, constraints and evidence',
      'agents':[{'id':id,'name':entries[id]['name'],'reason':sorted(set(selected[id]))} for id in ranked],
      'execution_waves':[p['agents'] for p in phases],'phases':phases,'suggested_skills':list(dict.fromkeys(skills)),
      'approval_boundaries':approvals,'routing_confidence':'medium' if any(hit.values()) else 'low',
      'abstention_required':triage_required or (not any(hit.values()) and not interpretation['candidate_domains']),'excluded_profiles':excluded_profiles,
      'deployment_authorized':False,'readiness_assessment':readiness,'availability':availability,
      'intent_analysis':interpretation,'phase_responsibility':phase_responsibility,
      'delegation_required':risk in ('high','critical') or mode=='AUDIT' or len([k for k,v in hit.items() if v])>1 or len(interpretation['candidate_domains'])>1,
      'operating_mode':'read_only_exploration' if mode=='EXPLORE' or stage in ('discovery','requirements') else 'task_scoped',
      'notice':'Candidate rules and declared intent are advisory, not complete semantic understanding, authority or execution. The primary must adjudicate coverage and invoke native delegation.'}


def assess(project, profile):
    """Assess To-Be only from documented scores; never infer requirements from filename heuristics."""
    if not isinstance(profile,dict):raise ValueError('Perfil precisa ser objeto')
    as_is=inspect_project(project)
    definition=load('architecture-dimensions.json')['fields']
    observed=profile.get('dimensions',{})
    if not isinstance(observed,dict):raise ValueError('Dimensions precisa ser objeto')
    validated=[]; missing=[];errors=[]
    for key,descriptor in definition.items():
        entry=observed.get(key,{})
        if not isinstance(entry,dict):raise ValueError('Dimensão precisa ser objeto: '+key)
        score=entry.get('score')
        evidence=entry.get('evidence')
        if score is None or not evidence:
            missing.append(key);continue
        if isinstance(score,bool) or not isinstance(score,int) or score not in (0,1,2,3):
            errors.append('Score deve ser inteiro 0..3: '+key);continue
        if not isinstance(evidence,str) or len(evidence.strip())<6:
            errors.append('Evidência insuficiente: '+key);continue
        validated.append((key,score,float(descriptor['weight']),evidence))
    if errors:raise ValueError('; '.join(errors))
    mean=round(sum(v*w for _,v,w,_ in validated)/sum(w for _,_,w,_ in validated),3) if validated else None
    to_be='undetermined' if missing else ('simple' if mean<=0.9 else 'intermediate' if mean<=1.8 else 'robust')
    critical=any(v==3 for k,v,w,e in validated if k in ('business_criticality','data_integrity','availability_recovery','security_compliance'))
    overrides=profile.get('mandatory_controls',[])
    if not isinstance(overrides,list):raise ValueError('mandatory_controls precisa ser lista')
    strong_controls=bool(critical or overrides)
    decisions=[]
    if critical:decisions.append('Alta criticidade identificada: reforçar controles de segurança/integridade/recuperação sem presumir microsserviços.')
    if overrides:decisions.append('Respeitar controles obrigatórios documentados: '+', '.join(map(str,overrides)))
    if missing:decisions.append('Não concluir To-Be antes de fundamentar as dimensões faltantes: '+', '.join(missing))
    if not missing:decisions.append('To-Be preliminar a confirmar pelo S03 mediante ADR, testes e requisitos; não implica tecnologia específica.')
    return {'as_is':as_is['architecture_as_is_heuristic'],'to_be_preliminary':to_be,'dimensions_provided':len(validated),
      'dimensions_missing':missing,'weighted_score':mean,'critical_control_override':strong_controls,
      'recommended_control_posture':'strict' if strong_controls else 'proportional',
      'business_criticality':next((v for k,v,w,e in validated if k=='business_criticality'),'unknown'),
      'decisions':decisions,'evidence_quality':'complete_declared_not_independently_verified' if not missing else 'insufficient',
      'warning':'O script confere estrutura declarada, não a veracidade da evidência. Revisão arquitetural humana/assistida continua necessária.'}

def validate():
    errors=[];r=load('agents.json')['agents'];t=load('taxonomy-v3.json');caps=t['capabilities'];ids={a['id'] for a in r}
    if len(r)!=29 or len(ids)!=29 or len({a['name'] for a in r})!=29:errors.append('Agentes diferentes de 29 ou duplicados')
    if len(caps)!=132 or len({c['id'] for c in caps})!=132:errors.append('132 capacidades não únicas')
    if len(t['domains'])!=12:errors.append('Macrodomínios diferentes de 12')
    for d,v in t['domains'].items():
        if sum(c['domain']==d for c in caps)!=v['count']:errors.append('Contagem de domínio incorreta '+d)
    for c in caps:
        if c['primary'] not in ids or not c['reviewers'] or not set(c['reviewers'])<=ids:errors.append('Sem guardião válido '+c['id'])
        if c['primary'] in c['reviewers']:errors.append('Autorrevisão de capacidade '+c['id'])
    for a in r:
        f=ROOT/a['file']
        if not f.exists():errors.append('Agente ausente '+str(f));continue
        try:
            doc=tomllib.loads(f.read_text(encoding='utf8'))
            if any(not doc.get(key) for key in ('name','description','developer_instructions')) or doc['name']!=a['name']:errors.append('Campos incorretos '+str(f))
        except Exception as exc:errors.append('TOML inválido '+str(exc))
    try:
        playbooks=load('specialist-playbooks-v1.json')
        if playbooks.get('schema_version')!=1 or set(playbooks.get('agents',{}))!=ids:
            errors.append('Playbooks não cobrem exatamente os agentes principais')
        else:
            for a in r:
                item=playbooks['agents'][a['id']]
                if item.get('name')!=a['name'] or not isinstance(item.get('checkpoints'),list) or len(item['checkpoints'])<3:
                    errors.append('Playbook incompleto '+a['id'])
        lifecycle=load('lifecycle-v1.json')
        stages=['discovery','requirements','architecture','experience','development','integration','data','verification','delivery','operations','evolution','decommission']
        phases=lifecycle.get('phases',[])
        if lifecycle.get('schema_version')!=1 or [p.get('id') for p in phases]!=stages:
            errors.append('Ciclo de vida inválido')
        else:
            for phase in phases:
                if not phase.get('criteria') or not set(phase.get('responsible',[]))<=ids:
                    errors.append('Critérios de ciclo de vida inválidos '+phase['id'])
    except (OSError,ValueError,KeyError,TypeError) as exc:
        errors.append('Metadados de plataforma inválidos '+str(exc))
    try:
        try:
            from .guardian_catalog import validate_catalog
        except ImportError:
            try:
                from tools.guardian_catalog import validate_catalog
            except ImportError:
                from guardian_catalog import validate_catalog
        validate_catalog(ROOT)
    except (OSError,ValueError,KeyError,TypeError) as exc:
        errors.append('Canonical catalog invalid: '+str(exc))
    skills=list((ROOT/'global'/'skills').glob('*/SKILL.md'))
    if len(skills)<8:errors.append('Conjunto mínimo de oito skills ausente')
    if len({p.parent.name for p in skills})!=len(skills):errors.append('Skills duplicadas')
    for p in skills:
        s=p.read_text(encoding='utf8')
        if not s.startswith('---\nname: ') or '\ndescription: ' not in s:errors.append('Frontmatter de skill inválido '+str(p))
    return {'ok':not errors,'errors':errors,'agents':len(r),'capabilities':len(caps),'domains':len(t['domains']),'skills':len(skills)}

def evals():
    cases=load('eval-cases.json')['cases'];failures=[]
    for case in cases:
        result=route(case['prompt'],mode=case.get('mode','auto'))
        ids={a['id'] for a in result['agents']}
        missing=sorted(set(case.get('must_include',[]))-ids)
        unexpected=sorted(ids&set(case.get('must_exclude',[])))
        if missing or unexpected or (case.get('risk') and result['risk']!=case['risk']):
            failures.append({'id':case['id'],'missing':missing,'unexpected':unexpected,'risk':result['risk'],'expected':case.get('risk')})
    return {'total':len(cases),'passed':len(cases)-len(failures),'failed':failures,
            'omissions':sum(len(f['missing']) for f in failures),
            'excesses':sum(len(f['unexpected']) for f in failures),
            'metric_scope':'Agent occurrences missing from must_include or present despite must_exclude. Unspecified agents are unscored.',
            'limitations':'Testes de roteador heurístico; não testam LLM, spawn real, qualidade do código ou produção.'}

def audit_template(project):
    return {'schema':'guardian-audit-2','project':str(Path(project).resolve()),'created_at':datetime.now(timezone.utc).isoformat(),
      'commit':'not_verified','note':'Template vazio; não representa auditoria realizada.',
      'capabilities':[{'id':c['id'],'status':'nao_verificado','reason':'Pendente','evidence':[],'severity':'unknown'} for c in load('taxonomy-v3.json')['capabilities']],
      'findings':[],'approvals':[],'limitations':['Nenhuma verificação foi realizada.']}

def gate(report):
    def invalid(message):
        return {'decision':'BLOCKED','errors':[message],'unverified':0,'partial_or_failed':0,'high_or_critical_failed':[], 'note':'Relatório inválido; nenhuma autorização concedida.'}
    if not isinstance(report,dict):return invalid('Relatório precisa ser objeto')
    if not isinstance(report.get('capabilities'),list):return invalid('Capabilities precisa ser lista')
    if any(not isinstance(c,dict) or not isinstance(c.get('id'),str) or not isinstance(c.get('status'),str) for c in report['capabilities']):
        return invalid('Capacidade precisa ter ID e status textuais')
    allowed={'atendido','parcial','nao_atendido','nao_aplicavel','nao_verificado'}
    valid={c['id'] for c in load('taxonomy-v3.json')['capabilities']};found=set();errors=[];unknown=partial=0;critical=[]
    for c in report.get('capabilities',[]):
        id=c.get('id');s=c.get('status')
        if id in found:errors.append('Capacidade duplicada '+str(id))
        found.add(id)
        if id not in valid or s not in allowed:errors.append('ID/status inválidos '+str(id));continue
        if c.get('severity') not in ('critical','high','medium','low','info','unknown'):
            errors.append('Severidade de capacidade inválida '+id)
        evidence=c.get('evidence')
        if s=='atendido' and (not isinstance(evidence,list) or not evidence or any(not isinstance(e,str) or not e.strip() for e in evidence)):errors.append('Atendido sem evidência textual válida '+id)
        reason=c.get('reason')
        if s=='nao_aplicavel' and (not isinstance(reason,str) or not reason.strip()):errors.append('N/A sem justificativa '+id)
        if s=='nao_verificado':unknown+=1
        if s in ('parcial','nao_atendido'):partial+=1
        if c.get('severity') in ('critical','high') and s in ('nao_atendido','parcial','nao_verificado'):critical.append(id)
    try:from .guardian_audit import validate_findings
    except ImportError:
        try:from tools.guardian_audit import validate_findings
        except ImportError:from guardian_audit import validate_findings
    warnings=validate_findings(report,errors,critical)
    if found!=valid:errors.append(f'Cobertura incompleta: {len(valid-found)} ausentes')
    decision='BLOCKED' if errors or critical else 'UNKNOWN' if unknown else 'CONDITIONAL' if partial else 'READY_FOR_HUMAN_REVIEW'
    return {'decision':decision,'errors':errors,'warnings':warnings,'unverified':unknown,'partial_or_failed':partial,'high_or_critical_failed':critical,
     'note':'Resultado lógico, não valida a autenticidade das evidências e NUNCA autoriza deployment.'}

def main():
    ap=argparse.ArgumentParser(description='Guardian v2: operação estática local, sem executar código de projeto.')
    sub=ap.add_subparsers(dest='cmd',required=True)
    p=sub.add_parser('inspect');p.add_argument('--project',default='.')
    p=sub.add_parser('route');p.add_argument('--project');g=p.add_mutually_exclusive_group(required=True);g.add_argument('--prompt');g.add_argument('--prompt-file');p.add_argument('--mode',choices=['auto','build','audit','remediate','explore'],default='auto')
    p.add_argument('--intent-file',type=Path,help='Strict primary-declared intent JSON; advisory only');p.add_argument('--stage',choices=[p['id'] for p in load('lifecycle-v1.json')['phases']])
    p.add_argument('--codex-home',type=Path,help='Inspect managed optional pack receipts, configuration and files')
    p.add_argument('--roles-file',type=Path,help='JSON list of current caller-declared roles')
    p.add_argument('--capabilities',type=Path,help='Capability JSON with hash-addressed spawn observation for this CLI and OS')
    p=sub.add_parser('assess');p.add_argument('--project',default='.');p.add_argument('--profile',required=True)
    sub.add_parser('validate');sub.add_parser('eval')
    p=sub.add_parser('audit-template');p.add_argument('--project',default='.');p.add_argument('--out',required=True)
    p=sub.add_parser('gate');p.add_argument('--report',required=True)
    a=ap.parse_args()
    try:
        if a.cmd=='inspect':out=inspect_project(a.project)
        elif a.cmd=='route':
            out=route(a.prompt if a.prompt is not None else Path(a.prompt_file).read_text(encoding='utf8'),
                      inspect_project(a.project) if a.project else None,a.mode,stage=a.stage,
                      intent_contract=json.loads(a.intent_file.read_text(encoding='utf8')) if a.intent_file else None,
                      codex_home=a.codex_home,
                      available_roles=json.loads(a.roles_file.read_text(encoding='utf8')) if a.roles_file else None,
                      capabilities=json.loads(a.capabilities.read_text(encoding='utf8')) if a.capabilities else None)
        elif a.cmd=='assess':out=assess(a.project,json.loads(Path(a.profile).read_text(encoding='utf8')))
        elif a.cmd=='validate':out=validate()
        elif a.cmd=='eval':out=evals()
        elif a.cmd=='audit-template':
            p=Path(a.out).expanduser().resolve()
            if p.exists():raise ValueError('Arquivo já existe; não será sobrescrito: '+str(p))
            p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(audit_template(a.project),ensure_ascii=False,indent=2),encoding='utf8')
            out={'created':str(p),'status':'132 capacidades não verificadas — template, não auditoria'}
        else:out=gate(json.loads(Path(a.report).read_text(encoding='utf8')))
        print(json.dumps(out,ensure_ascii=False,indent=2))
        return 1 if out.get('ok') is False or out.get('failed') or out.get('errors') or out.get('decision')=='BLOCKED' else 0
    except (ValueError,OSError,KeyError,json.JSONDecodeError) as ex:
        print(json.dumps({'error':str(ex)},ensure_ascii=False),file=sys.stderr);return 2
if __name__=='__main__':sys.exit(main())
