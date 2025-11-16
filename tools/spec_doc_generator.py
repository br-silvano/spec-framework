"""
Spec-Driven Documentation Generator

Gera documentação automaticamente a partir de arquivos .spec.yaml
Pode ser executado como CLI ou integrado em CI/CD pipeline
"""

import yaml
from pathlib import Path
from typing import Dict, Any, List
from dataclasses import dataclass
from datetime import datetime


@dataclass
class DocumentationConfig:
    """Configuração para geração de documentação"""
    specs_dir: Path
    output_dir: Path
    format: str = "markdown"  # markdown, html, confluence
    include_diagrams: bool = True


class SpecParser:
    """Parser para arquivos de especificação"""
    
    def parse_project_spec(self, spec_path: Path) -> Dict[str, Any]:
        """Carrega e valida especificação do projeto"""
        with open(spec_path, 'r', encoding='utf-8') as f:
            spec = yaml.safe_load(f)
        
        self._validate_project_spec(spec)
        return spec
    
    def parse_feature_spec(self, spec_path: Path) -> Dict[str, Any]:
        """Carrega e valida especificação de feature"""
        with open(spec_path, 'r', encoding='utf-8') as f:
            spec = yaml.safe_load(f)
        
        self._validate_feature_spec(spec)
        return spec
    
    def _validate_project_spec(self, spec: Dict[str, Any]) -> None:
        """Valida estrutura da especificação do projeto"""
        required_keys = ['project', 'tech_stack', 'architecture']
        for key in required_keys:
            if key not in spec:
                raise ValueError(f"Missing required key in project spec: {key}")
    
    def _validate_feature_spec(self, spec: Dict[str, Any]) -> None:
        """Valida estrutura da especificação de feature"""
        required_keys = ['feature', 'business_rules', 'use_cases']
        for key in required_keys:
            if key not in spec:
                raise ValueError(f"Missing required key in feature spec: {key}")


class MarkdownGenerator:
    """Gerador de documentação em Markdown"""
    
    def generate_project_overview(self, spec: Dict[str, Any]) -> str:
        """Gera visão geral do projeto"""
        project = spec['project']
        tech_stack = spec['tech_stack']
        architecture = spec['architecture']
        
        md = f"""# {project['name']}

**Versão:** {project['version']}

## Descrição

{project['description']}

## Contexto de Domínio

**Domínio:** {spec['context']['domain']}

### Bounded Contexts

"""
        for bc in spec['context']['bounded_contexts']:
            md += f"- **{bc['name']}**: {bc['description']}\n"
        
        md += f"""

## Stack Tecnológica

- **Frontend:** {tech_stack['frontend']}
- **Backend:** {tech_stack['backend']}
- **Database:** {tech_stack['database']}
- **AI/ML:** {tech_stack['ai']}

## Arquitetura

**Estilo:** {architecture['style']}

### Princípios

"""
        for principle in architecture['principles']:
            md += f"- {principle}\n"
        
        md += "\n### Camadas\n\n"
        for layer in architecture['layers']:
            md += f"**{layer['name']}**\n"
            md += f"- Responsabilidade: {layer['responsibility']}\n\n"
        
        return md
    
    def generate_feature_documentation(self, spec: Dict[str, Any]) -> str:
        """Gera documentação completa de uma feature"""
        feature = spec['feature']
        
        md = f"""# Feature: {feature['name']}

**ID:** {feature['id']}  
**Bounded Context:** {feature['bounded_context']}  
**Status:** {feature['status']}

## Descrição

{feature['description']}

## Regras de Negócio

"""
        for rule in spec['business_rules']:
            md += f"### {rule['id']}: {rule['rule']}\n\n"
            md += f"**Validação:** {rule['validation']}\n\n"
        
        md += "## Modelo de Domínio\n\n"
        
        if 'entities' in spec['domain_model']:
            md += "### Entidades\n\n"
            for entity in spec['domain_model']['entities']:
                md += f"#### {entity['name']}\n\n"
                md += "**Atributos:**\n\n"
                
                for attr in entity['attributes']:
                    required = " (obrigatório)" if attr.get('required') else ""
                    default = f" [default: {attr.get('default')}]" if 'default' in attr else ""
                    md += f"- `{attr['name']}`: {attr['type']}{required}{default}\n"
                
                md += "\n**Comportamentos:**\n\n"
                for behavior in entity['behaviors']:
                    md += f"- `{behavior}`\n"
                
                md += "\n"
        
        if 'value_objects' in spec['domain_model']:
            md += "### Value Objects\n\n"
            for vo in spec['domain_model']['value_objects']:
                md += f"#### {vo['name']}\n\n"
                md += f"- Validação: {vo['validation']}\n"
                md += f"- Imutável: {'Sim' if vo['immutable'] else 'Não'}\n\n"
        
        md += "## Casos de Uso\n\n"
        
        for uc in spec['use_cases']:
            md += f"### {uc['name']}\n\n"
            md += f"**Ator:** {uc['actor']}\n\n"
            
            md += "**Input:**\n\n"
            for inp in uc['input']:
                for key, value in inp.items():
                    md += f"- `{key}`: {value}\n"
            
            md += "\n**Output:**\n\n"
            for out in uc['output']:
                for key, value in out.items():
                    md += f"- `{key}`: {value}\n"
            
            md += f"\n**Fluxo:**\n\n{uc['flow']}\n\n"
            
            md += "**Exceções:**\n\n"
            for exc in uc['exceptions']:
                for exc_name, exc_desc in exc.items():
                    md += f"- `{exc_name}`: {exc_desc}\n"
            
            md += "\n"
        
        md += "## API Endpoints\n\n"
        
        for endpoint in spec['api_endpoints']:
            md += f"### `{endpoint['method']} {endpoint['path']}`\n\n"
            md += f"{endpoint['description']}\n\n"
            
            md += "**Request Body:**\n```json\n"
            md += yaml.dump(endpoint['request_body'], default_flow_style=False)
            md += "```\n\n"
            
            md += "**Responses:**\n\n"
            for status, response in endpoint['responses'].items():
                md += f"**{status}:**\n```json\n"
                md += yaml.dump(response, default_flow_style=False)
                md += "```\n\n"
        
        md += "## Database Schema\n\n"
        
        for table in spec['database']['tables']:
            md += f"### Tabela: `{table['name']}`\n\n"
            md += "| Coluna | Tipo | Constraints |\n"
            md += "|--------|------|-------------|\n"
            
            for col in table['columns']:
                constraints = []
                if col.get('primary_key'):
                    constraints.append("PK")
                if col.get('unique'):
                    constraints.append("UNIQUE")
                if col.get('nullable') is False:
                    constraints.append("NOT NULL")
                if 'foreign_key' in col:
                    constraints.append(f"FK -> {col['foreign_key']}")
                
                md += f"| {col['name']} | {col['type']} | {', '.join(constraints) if constraints else '-'} |\n"
            
            if 'indexes' in table:
                md += f"\n**Indexes:** {', '.join(table['indexes'])}\n"
            
            md += "\n"
        
        md += "## Testes\n\n"
        
        md += "### Testes Unitários\n\n"
        for test in spec['tests']['unit_tests']:
            md += f"- {test}\n"
        
        md += "\n### Testes de Integração\n\n"
        for test in spec['tests']['integration_tests']:
            md += f"- {test}\n"
        
        md += f"\n## Dependências\n\n"
        
        if spec['dependencies']['external']:
            md += "**Externas:**\n\n"
            for dep in spec['dependencies']['external']:
                md += f"- {dep}\n"
        
        md += f"\n---\n\n*Documentação gerada automaticamente em {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*\n"
        
        return md


class DocumentationGenerator:
    """Orquestrador da geração de documentação"""
    
    def __init__(self, config: DocumentationConfig):
        self.config = config
        self.parser = SpecParser()
        self.markdown_generator = MarkdownGenerator()
    
    def generate_all(self) -> None:
        """Gera toda a documentação do projeto"""
        print("🚀 Iniciando geração de documentação...")
        
        # Criar diretório de saída
        self.config.output_dir.mkdir(parents=True, exist_ok=True)
        
        # Gerar overview do projeto
        project_spec_path = self.config.specs_dir / "project.spec.yaml"
        if project_spec_path.exists():
            print(f"📄 Processando {project_spec_path}...")
            spec = self.parser.parse_project_spec(project_spec_path)
            doc = self.markdown_generator.generate_project_overview(spec)
            
            output_path = self.config.output_dir / "README.md"
            output_path.write_text(doc, encoding='utf-8')
            print(f"✅ Gerado: {output_path}")
        
        # Gerar documentação de features
        features_dir = self.config.specs_dir / "features"
        if features_dir.exists():
            for spec_file in features_dir.glob("*.spec.yaml"):
                print(f"📄 Processando {spec_file}...")
                spec = self.parser.parse_feature_spec(spec_file)
                doc = self.markdown_generator.generate_feature_documentation(spec)
                
                feature_name = spec_file.stem.replace('.spec', '')
                output_path = self.config.output_dir / f"{feature_name}.md"
                output_path.write_text(doc, encoding='utf-8')
                print(f"✅ Gerado: {output_path}")
        
        print("\n🎉 Documentação gerada com sucesso!")


# CLI Interface
def main():
    """Função principal para execução via CLI"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Gera documentação a partir de specs YAML"
    )
    parser.add_argument(
        "--specs-dir",
        type=Path,
        default=Path("specs"),
        help="Diretório com arquivos .spec.yaml"
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("docs"),
        help="Diretório de saída da documentação"
    )
    parser.add_argument(
        "--format",
        choices=["markdown", "html"],
        default="markdown",
        help="Formato de saída"
    )
    
    args = parser.parse_args()
    
    config = DocumentationConfig(
        specs_dir=args.specs_dir,
        output_dir=args.output_dir,
        format=args.format
    )
    
    generator = DocumentationGenerator(config)
    generator.generate_all()


if __name__ == "__main__":
    main()
