# Desafio-final-Santander-DIO-Cyber-Seguranca

# DIO Agent — Mentor de Cibersegurança (Análise de Vulnerabilidades)

Evolução do **DIO Agent** para atuar como mentor defensivo em cibersegurança, ajudando estudantes a investigar falhas, avaliar riscos e aplicar boas práticas de correção em ambiente controlado.

> **Aviso de Laboratório:** Todos os testes, códigos e análises deste projeto foram realizados em ambiente local e controlado com fins educacionais.

---

## Especialização Adicionada ao Agente

Em vez de entregar respostas prontas ou comandos soltos, o agente foi direcionado para conduzir o estudante pelo raciocínio de análise de vulnerabilidades:

1. **Entender o cenário** (contexto, ambiente de laboratório/produção, tecnologia e comportamento observado).
2. **Explicar conceitos** (o que é a falha, por que acontece e qual princípio de segurança é afetado).
3. **Avaliar o risco** (identificação técnica, impacto, probabilidade e severidade).
4. **Investigar com método** (explicando o objetivo antes de ferramentas ou comandos).
5. **Recomendar melhorias e verificar o aprendizado** (medidas defensivas e fechamento didático).

---

## Arquivos Criados e Alterados

* `skills/vulnerability-analysis/SKILL.md`: roteiro com regras defensivas e etapas da análise de vulnerabilidades.
* `skills/vulnerability-analysis/README.md`: documentação explicativa da skill para pessoas.
* `agent/knowledge/security-basic.md`: base conceitual com vulnerabilidade, ameaça, risco, tríade CID e boas práticas.
* `agent/persona.md`: extensão da persona com a especialização em segurança.
* `AGENTS.md`: registro da skill e da base de conhecimento para orientação do agente.
* `app.py`: exemplo refatorado de autenticação com SQLite usando consulta parametrizada (`?`) e hash `PBKDF2-SHA256` com *salt* e comparação em tempo constante.

---

## Como Rodar no Hermes

Abra o terminal **na raiz do projeto** (`dio-agent`) para que o agente encontre os arquivos locais e inicie o Hermes:

```powershell
cd caminho\para\dio-agent
hermes
```

---

## Evidências e Capturas de Tela

### Configuração do Agente, Persona e Skill
![Configuração em AGENTS.md](prints/Agents.png)
![Especialização em persona.md](prints/Persona.png)
![Roteiro em SKILL.md](prints/Skill.png)
![Documentação da skill em README.md](prints/Reardme.png)

### Base de Conhecimento e Refatoração do Código
![Base de conhecimento de segurança](prints/Securyty-basic.png)
![Código refatorado em app.py](prints/app_corrigido.png)

### Execução no Hermes
![Hermes em execução](prints/Hermes.png)
![Análise de código no Hermes](prints/app_Defeituoso.png)

---

## Melhoria Escolhida

* **Padronização da avaliação de risco e refatoração defensiva de autenticação:** Estruturei a análise em impacto, probabilidade e severidade e evoluí o fluxo de login em Python para consultas parametrizadas com `PBKDF2-SHA256` (`salt` e iterações controladas), reforçando a importância de validar entradas e evitar senhas em texto puro.
