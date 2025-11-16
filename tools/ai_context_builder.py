"""
AI Context Builder

Constrói contexto rico para alimentar LLMs durante desenvolvimento
Usa as specs como fonte única de verdade
"""

import yaml
from pathlib import Path
from typing import Dict, Any, List, Optional


class AIContextBuilder:
    """Constrói contexto estruturado para LLMs"""
    
    def __init__(self, specs_dir: Path):
        self.specs_dir = specs_dir
        self.project_spec = self._load_project_spec()
    
    def _load_project_spec(self) -> Dict[str, Any]:
        """Carrega especificação do projeto"""
        spec_path = self.specs_dir / "project.spec.yaml"
        if not spec_path.exists():
            raise FileNotFoundError(f"Project spec not found: {spec_path}")
        
        with open(spec_path, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)
    
    def _load_feature_spec(self, feature_name: str) -> Dict[str, Any]:
        """Carrega especificação de uma feature"""
        spec_path = self.specs_dir / "features" / f"{feature_name}.spec.yaml"
        if not spec_path.exists():
            raise FileNotFoundError(f"Feature spec not found: {spec_path}")
        
        with open(spec_path, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)
    
    def build_project_context(self) -> str:
        """Constrói contexto geral do projeto"""
        spec = self.project_spec
        
        context = f"""# CONTEXTO DO PROJETO

## Informações Básicas
- Projeto: {spec['project']['name']}
- Versão: {spec['project']['version']}
- Domínio: {spec['context']['domain']}
- Descrição: {spec['project']['description']}

## Stack Tecnológica
- Frontend: {spec['tech_stack']['frontend']}
- Backend: {spec['tech_stack']['backend']}
- Database: {spec['tech_stack']['database']}
- AI/ML: {spec['tech_stack']['ai']}

## Arquitetura
- Estilo: {spec['architecture']['style']}

### Princípios Arquiteturais
{self._format_list(spec['architecture']['principles'])}

### Camadas
"""
        for layer in spec['architecture']['layers']:
            context += f"- **{layer['name']}**: {layer['responsibility']}\n"
        
        context += f"""

## Convenções de Código

### Nomenclatura
- Classes: {spec['conventions']['naming']['classes']}
- Funções: {spec['conventions']['naming']['functions']}
- Constantes: {spec['conventions']['naming']['constants']}

### Organização
- Estrutura: {spec['conventions']['file_organization']}

### Testes
- Testes unitários: {spec['conventions']['testing']['unit_tests']}
- Testes de integração: {spec['conventions']['testing']['integration_tests']}
- Cobertura alvo: {spec['conventions']['testing']['coverage_target']}

## Diretrizes de Estilo

{spec['ai_context']['code_style']}

## Diretrizes de Design

{spec['ai_context']['design_guidelines']}

## Gatilhos para Refatoração

{self._format_list(spec['ai_context']['refactoring_triggers'])}
"""
        return context
    
    def build_feature_context(
        self, 
        feature_name: str,
        include_project_context: bool = True
    ) -> str:
        """Constrói contexto específico de uma feature"""
        
        context = ""
        
        if include_project_context:
            context += self.build_project_context()
            context += "\n\n---\n\n"
        
        spec = self._load_feature_spec(feature_name)
        feature = spec['feature']
        
        context += f"""# CONTEXTO DA FEATURE: {feature['name']}

## Informações Básicas
- ID: {feature['id']}
- Bounded Context: {feature['bounded_context']}
- Status: {feature['status']}
- Descrição: {feature['description']}

## Regras de Negócio

"""
        for rule in spec['business_rules']:
            context += f"### {rule['id']}: {rule['rule']}\n"
            context += f"Validação: {rule['validation']}\n\n"
        
        context += "## Modelo de Domínio\n\n"
        
        # Entidades
        if 'entities' in spec['domain_model']:
            context += "### Entidades\n\n"
            for entity in spec['domain_model']['entities']:
                context += f"#### {entity['name']}\n"
                context += "Atributos:\n"
                for attr in entity['attributes']:
                    context += f"- {attr['name']}: {attr['type']}"
                    if attr.get('required'):
                        context += " (obrigatório)"
                    context += "\n"
                
                context += "\nComportamentos:\n"
                for behavior in entity['behaviors']:
                    context += f"- {behavior}\n"
                context += "\n"
        
        # Value Objects
        if 'value_objects' in spec['domain_model']:
            context += "### Value Objects\n\n"
            for vo in spec['domain_model']['value_objects']:
                context += f"#### {vo['name']}\n"
                context += f"- Validação: {vo['validation']}\n"
                context += f"- Imutável: {vo['immutable']}\n\n"
        
        # Casos de Uso
        context += "## Casos de Uso\n\n"
        for uc in spec['use_cases']:
            context += f"### {uc['name']}\n"
            context += f"Ator: {uc['actor']}\n\n"
            context += "Input:\n"
            for inp in uc['input']:
                context += f"- {inp}\n"
            context += "\nOutput:\n"
            for out in uc['output']:
                context += f"- {out}\n"
            context += f"\nFluxo:\n{uc['flow']}\n\n"
        
        # Instruções específicas para a IA
        if 'ai_instructions' in spec:
            context += f"""
## INSTRUÇÕES ESPECÍFICAS PARA IMPLEMENTAÇÃO

{spec['ai_instructions']}
"""
        
        return context
    
    def build_task_context(
        self, 
        feature_name: str,
        task_description: str,
        relevant_files: Optional[List[str]] = None
    ) -> str:
        """Constrói contexto para uma tarefa específica"""
        
        context = self.build_feature_context(feature_name, include_project_context=True)
        
        context += f"""

---

# TAREFA ATUAL

{task_description}

"""
        
        if relevant_files:
            context += "## Arquivos Relevantes\n\n"
            for file in relevant_files:
                context += f"- {file}\n"
        
        context += """

## Checklist de Implementação

[ ] Código segue princípios SOLID
[ ] Type hints em todas as funções
[ ] Docstrings em classes e métodos públicos
[ ] Validações no lugar correto (domínio)
[ ] Testes unitários escritos
[ ] Sem lógica de negócio em controllers
[ ] Nomes claros e descritivos
[ ] Código legível e auto-explicativo
"""
        
        return context
    
    def _format_list(self, items: List[str]) -> str:
        """Formata lista de itens"""
        return "\n".join([f"- {item}" for item in items])
    
    def save_context_to_file(self, context: str, output_path: Path) -> None:
        """Salva contexto em arquivo para uso posterior"""
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(context, encoding='utf-8')


# Exemplo de uso com LangChain
class SpecDrivenAIAssistant:
    """Assistente de IA alimentado por specs"""
    
    def __init__(self, specs_dir: Path):
        self.context_builder = AIContextBuilder(specs_dir)
    
    def create_system_prompt(self, feature_name: str) -> str:
        """Cria system prompt com contexto da feature"""
        base_context = self.context_builder.build_feature_context(feature_name)
        
        system_prompt = f"""Você é um assistente especializado em desenvolvimento de software.

{base_context}

## Sua Responsabilidade

Você deve ajudar a implementar código seguindo RIGOROSAMENTE as especificações acima.

Sempre:
- Siga os princípios SOLID
- Use type hints
- Escreva código claro e legível
- Valide regras de negócio no domínio
- Separe responsabilidades por camadas
- Sugira testes relevantes

Nunca:
- Coloque lógica de negócio em controllers
- Ignore as regras de negócio especificadas
- Use nomes genéricos ou ambíguos
- Escreva código sem type hints
"""
        return system_prompt
    
    def ask_for_implementation(
        self, 
        feature_name: str,
        user_request: str,
        llm_client  # Seu cliente LangChain/OpenAI/etc
    ) -> str:
        """Faz requisição à IA com contexto completo"""
        system_prompt = self.create_system_prompt(feature_name)
        
        # Exemplo com LangChain (adaptável para qualquer LLM)
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_request}
        ]
        
        # return llm_client.invoke(messages)
        return "Implementação com contexto completo das specs"


# CLI
def main():
    """Função principal CLI"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Constrói contexto para IA a partir de specs"
    )
    parser.add_argument(
        "--specs-dir",
        type=Path,
        default=Path("specs"),
        help="Diretório com specs"
    )
    parser.add_argument(
        "--feature",
        type=str,
        required=True,
        help="Nome da feature"
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="Arquivo de saída (opcional)"
    )
    parser.add_argument(
        "--task",
        type=str,
        help="Descrição da tarefa específica (opcional)"
    )
    
    args = parser.parse_args()
    
    builder = AIContextBuilder(args.specs_dir)
    
    if args.task:
        context = builder.build_task_context(args.feature, args.task)
    else:
        context = builder.build_feature_context(args.feature)
    
    if args.output:
        builder.save_context_to_file(context, args.output)
        print(f"✅ Contexto salvo em: {args.output}")
    else:
        print(context)


if __name__ == "__main__":
    main()
