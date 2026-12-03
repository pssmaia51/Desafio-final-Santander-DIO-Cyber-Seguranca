# Fundamentos de Segurança da Informação

Base conceitual usada para contextualizar falhas, avaliar riscos e orientar medidas defensivas durante análises de segurança.

---

## 1. Vulnerabilidade
* **O que é:** Uma fraqueza ou falha em um sistema, código, configuração, processo ou controle de segurança que pode ser explorada por uma ameaça.
* **Exemplos práticos:** Concatenar entrada do usuário direto em consulta SQL (SQL Injection), deixar portas ou serviços administrativos expostos sem proteção, ou armazenar senhas em texto puro.
* **Ponto de atenção:** Uma vulnerabilidade por si só não causa o incidente; ela representa a brecha que permite que algo aconteça.

---

## 2. Ameaça
* **O que é:** Qualquer fonte, ação, evento ou agente capaz de explorar uma vulnerabilidade e causar dano ou efeito indesejado.
* **Tipos comuns:**
  * **Ameaças humanas:** Atacantes externos, insiders mal-intencionados ou erros operacionais/configuração acidental.
  * **Ameaças técnicas/automatizadas:** Scanners automatizados, malware, credenciais vazadas ou scripts de exploração.
  * **Ameaças ambientais/operacionais:** Falha de energia, indisponibilidade de rede ou perda de hardware.

---

## 3. Risco
* **O que é:** A combinação entre a **probabilidade** de uma ameaça explorar uma vulnerabilidade e o **impacto** que isso pode gerar no sistema, nos dados ou no negócio.
* **Como avaliar na prática:**
  * **Impacto:** Qual o dano potencial se ocorrer? (Ex.: exposição de credenciais, perda de dados, indisponibilidade de serviço, acesso indevido).
  * **Probabilidade:** Quão viável ou frequente é a ocorrência nesse cenário? (Ex.: serviço exposto na internet sem autenticação vs. recurso isolado em rede interna).
  * **Severidade:** Síntese da prioridade de ação (**Baixa**, **Média**, **Alta** ou **Crítica**), considerando impacto, probabilidade e o contexto do ambiente (laboratório vs. produção).

---

## 4. Tríade CID (Confidencialidade, Integridade e Disponibilidade)
* **Confidencialidade:** Garante que a informação seja acessada apenas por pessoas, processos ou sistemas autorizados.
  * *Exemplo de impacto:* Vazamento de senhas, dados pessoais ou segredos de aplicação.
* **Integridade:** Garante que os dados e sistemas permaneçam exatos, completos e não alterados de forma não autorizada.
  * *Exemplo de impacto:* Modificação indevida de registros no banco, alteração de código ou adulteração de arquivos.
* **Disponibilidade:** Garante que sistemas, redes e dados estejam acessíveis e funcionais quando necessários.
  * *Exemplo de impacto:* Derrubada de um serviço, bloqueio de acesso ou indisponibilidade após falha/ataque.

---

## 5. Boas Práticas Defensivas
* **Princípio do menor privilégio:** Conceder apenas as permissões mínimas necessárias para cada usuário, serviço ou processo cumprir sua função.
* **Validação e tratamento seguro de entradas:** Tratar toda entrada externa como não confiável e usar consultas parametrizadas, validações de tipo/formato e saídas seguras.
* **Gestão segura de segredos e autenticação:** Não deixar senhas ou chaves fixas no código; usar variáveis de ambiente/cofres, hashes fortes com salt e controles de acesso adequados.
* **Redução de superfície de ataque:** Desativar serviços/portas desnecessários, manter dependências atualizadas e revisar configurações padrão.
* **Monitoramento, logs e recuperação:** Registrar eventos relevantes para investigação, manter backups testados e validar correções após aplicar melhorias.