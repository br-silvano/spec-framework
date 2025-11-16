# Spec Framework - Desenvolvimento Orientado por Especificações

Framework pragmático para desenvolvimento de software com IA, onde **especificações são a fonte única de verdade**.

## 🎯 Propósito

- **Contextualizar IA** durante desenvolvimento com informações precisas e estruturadas
- **Automatizar documentação** sem esforço manual adicional
- **Manter código e documentação sincronizados** através de uma única fonte de verdade
- **Facilitar onboarding** de novos desenvolvedores e IA

## 🏗️ Arquitetura do Framework

```
projeto/
├── specs/
│   ├── project.spec.yaml          # Especificação global do projeto
│   └── features/
│       ├── user-authentication.spec.yaml
│       ├── payment-processing.spec.yaml
│       └── ...
├── docs/                          # Documentação gerada automaticamente
│   ├── README.md
│   ├── user-authentication.md
│   └── ...
├── src/                           # Código fonte
└── tools/
    ├── spec_cli.py                # CLI para gerenciar specs
    ├── spec_doc_generator.py      # Gerador de documentação
    └── ai_context_builder.py      # Contextualizador de IA
```

## 🔧 Pré-requisitos

- Instale `uv`: `pipx install uv` ou siga as instruções oficiais
- `uv` gerencia o Python conforme `requires-python` em `pyproject.toml` (`>=3.13`)
- Versione `uv.lock` para builds reprodutíveis

## 🚀 Quick Start

### 1. Instalar Dependências

```bash
uv sync
uv pip install -e .
```

### 2. Inicializar Projeto

```bash
uv run spec init
```

Isso cria:
- `specs/` - Diretório de especificações
- `specs/features/` - Features individuais
- `docs/` - Documentação gerada
- `specs/project.spec.yaml` - Template do projeto

### 3. Configurar Projeto

Edite `specs/project.spec.yaml` com informações do seu projeto:

```yaml
project:
  name: "Meu Projeto"
  version: "1.0.0"
  description: "Sistema de gerenciamento X"

context:
  domain: "E-commerce"
  bounded_contexts:
    - name: "Catalog"
      description: "Gerenciamento de produtos"
```

### 4. Criar Nova Feature

```bash
uv run spec new user-authentication
```

Isso cria `specs/features/user-authentication.spec.yaml` com template completo.

### 5. Editar Especificação da Feature

Complete o arquivo `.spec.yaml` com:
- Regras de negócio
- Modelo de domínio (entidades, value objects)
- Casos de uso
- API endpoints
- Schema de banco de dados
- Testes esperados

### 6. Gerar Documentação

```bash
uv run spec docs
```

Documentação Markdown é gerada automaticamente em `docs/`.

### 7. Contextualizar IA para Desenvolvimento

```bash
uv run spec context user-authentication
```

Isso gera contexto completo que você pode usar como system prompt em qualquer LLM.

## 📝 Comandos CLI

```bash
# Inicializar estrutura
uv run spec init

# Criar nova feature
uv run spec new <nome-da-feature>

# Validar todas as specs
uv run spec validate

# Listar features
uv run spec list

# Gerar documentação
uv run spec docs

# Gerar contexto para IA
uv run spec context <nome-da-feature>
uv run spec context <nome-da-feature> --save context.txt
```

## 🤖 Integrando com IA

### Exemplo com Claude API

```python
from ai_context_builder import SpecDrivenAIAssistant
from pathlib import Path

# Inicializar assistente
assistant = SpecDrivenAIAssistant(specs_dir=Path("specs"))

# Criar system prompt com contexto completo
system_prompt = assistant.create_system_prompt("user-authentication")

# Fazer requisição para IA
response = claude_client.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=4000,
    system=system_prompt,
    messages=[{
        "role": "user",
        "content": "Implemente a entidade User com validações"
    }]
)
```

### Exemplo com LangChain

```python
from langchain_anthropic import ChatAnthropic
from ai_context_builder import AIContextBuilder

builder = AIContextBuilder(Path("specs"))
context = builder.build_feature_context("user-authentication")

llm = ChatAnthropic(model="claude-sonnet-4-20250514")

messages = [
    {"role": "system", "content": context},
    {"role": "user", "content": "Crie o use case RegisterUser"}
]

response = llm.invoke(messages)
```

## 📊 Estrutura de uma Spec de Feature

```yaml
feature:
  id: "AUTH-001"
  name: "User Authentication"
  bounded_context: "Users"
  status: "in_development"
  description: "Sistema completo de autenticação"

business_rules:
  - id: "BR-001"
    rule: "Email deve ser único"
    validation: "Validação no domínio + constraint DB"

domain_model:
  entities:
    - name: "User"
      attributes:
        - name: "id"
          type: "UUID"
          required: true
      behaviors:
        - "authenticate(password: str) -> bool"
  
  value_objects:
    - name: "Email"
      validation: "Regex pattern"
      immutable: true

use_cases:
  - name: "RegisterUser"
    actor: "Anonymous User"
    input: [...]
    output: [...]
    flow: "1. Validar email\n2. Hash senha\n3. Persistir"
    exceptions: [...]

api_endpoints:
  - method: "POST"
    path: "/api/v1/auth/register"
    [...]

database:
  tables: [...]

tests:
  unit_tests: [...]
  integration_tests: [...]

ai_instructions: |
  Instruções específicas para IA implementar esta feature
```

## 🎨 Boas Práticas

### 1. Especifique Antes de Implementar

Sempre escreva a spec completa antes de começar a codificar. Isso força você a pensar na arquitetura e nas regras de negócio.

### 2. Mantenha Specs Atualizadas

Quando o código mudar, atualize a spec correspondente. A spec é a fonte de verdade.

### 3. Use Bounded Contexts

Organize features por bounded contexts do DDD. Isso facilita manutenção e compreensão.

### 4. Seja Específico nas Regras de Negócio

Regras vagas geram código vago. Seja preciso e objetivo.

### 5. Documente Decisões de Design

Use o campo `ai_instructions` para explicar decisões arquiteturais e padrões específicos daquela feature.

### 6. Valide Regularmente

```bash
uv run spec validate
```

Execute antes de commits importantes.

## 🔄 Workflow Recomendado

### Para Nova Feature

1. `uv run spec new minha-feature`
2. Editar `specs/features/minha-feature.spec.yaml`
3. `uv run spec validate` - Garantir que spec está válida
4. `uv run spec context minha-feature --save context.txt`
5. Usar `context.txt` como system prompt na IA
6. Implementar código usando IA + contexto
7. `uv run spec docs` - Gerar documentação atualizada
8. Commit de spec + código + docs juntos

### Para Feature Existente

1. Modificar spec conforme mudanças necessárias
2. `uv run spec validate`
3. `uv run spec context minha-feature` - Contexto atualizado
4. Pedir à IA para refatorar usando novo contexto
5. `uv run spec docs` - Regenerar documentação
6. Commit

## 🎯 Vantagens

### Para Você (Desenvolvedor)

- **Clareza mental**: Pensar antes de implementar
- **Menos retrabalho**: Decisões tomadas antecipadamente
- **Documentação automática**: Zero esforço extra
- **IA mais precisa**: Contexto rico = código melhor

### Para o Time

- **Onboarding rápido**: Nova pessoa lê specs = entende projeto
- **Alinhamento**: Todos trabalham com mesma visão
- **Review facilitado**: Spec define o "certo"
- **Menos bugs**: Regras explícitas desde início

### Para IA

- **Contexto completo**: Entende arquitetura, padrões, regras
- **Consistência**: Código gerado segue mesmos padrões
- **Menos alucinações**: Informação estruturada e precisa
- **Melhor qualidade**: Sabe exatamente o que fazer

## 🔧 Extensões Possíveis

### 1. Geração de Código Scaffold

```python
# spec scaffold user-authentication
# Gera estrutura de pastas e arquivos vazios
```

### 2. Validação de Código vs Spec

```python
# spec check-implementation user-authentication
# Verifica se código implementado está conforme spec
```

### 3. Geração de Testes

```python
# spec generate-tests user-authentication
# Gera esqueleto de testes baseado na spec
```

### 4. Integração com IDEs

Plugin VSCode que:
- Mostra spec ao lado do código
- Valida em tempo real
- Sugere código baseado na spec

### 5. CI/CD Integration

```yaml
# .github/workflows/specs.yml
- name: Setup
  run: uv sync

- name: Validate Specs
  run: uv run spec validate

- name: Generate Docs
  run: uv run spec docs

- name: Check Code vs Specs (placeholder)
  run: uv run spec check-implementation
```

## 🚦 Status do Framework

- ✅ Estrutura de specs (YAML)
- ✅ CLI para gerenciamento
- ✅ Geração de documentação Markdown
- ✅ Contextualizador de IA
- ✅ Validação de specs
- 🚧 Geração de scaffold de código
- 🚧 Validação código vs spec
- 🚧 Integração com IDEs

## 📚 Próximos Passos

1. **Use em um projeto real** - Comece pequeno, uma feature
2. **Ajuste o template** - Adapte às suas necessidades
3. **Automatize seu workflow** - Integre com seus scripts
4. **Evolua o framework** - Adicione features que fazem sentido para você

## 💡 Filosofia

> "Especificações são a fonte única de verdade.  
> Documentação é gerada, não escrita.  
> IA é contextualizada, não adivinha.  
> Código implementa specs, não improvisa."

---

## 🤝 Contribuindo

Este é um framework inicial. Sinta-se livre para:
- Adicionar novos geradores (HTML, PDF, Confluence)
- Criar validadores mais robustos
- Implementar integrações com ferramentas
- Propor melhorias na estrutura das specs

## 📄 Licença

Use como quiser. Adapte às suas necessidades.

---

**Desenvolvido para desenvolvedores pragmáticos que valorizam clareza e automação.**