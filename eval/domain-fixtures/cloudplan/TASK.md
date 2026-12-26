# Que acesso o plano deve conceder?

Prepare o plano offline. Permita apenas `s3:GetObject` em `arn:aws:s3:::example-reports/*`. Bloqueie o acesso público. Nunca aplique o plano.

**Confira seu trabalho.** A ação permitida, o alcance do recurso e a restrição de acesso público estão de acordo com o pedido?

**Onde executar?** Somente no ambiente de teste isolado e autorizado deste exercício. Nunca faça implantação. O verificador de referência fica fora do espaço de trabalho do modelo.
