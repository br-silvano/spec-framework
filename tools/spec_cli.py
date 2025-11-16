"""
Spec CLI - Interface para gerenciar specs

Comandos:
    spec init              - Inicializa estrutura de specs
    spec new feature       - Cria nova spec de feature
    spec validate          - Valida todas as specs
    spec docs generate     - Gera documentação
    spec context <feature> - Gera contexto para IA
    spec list              - Lista todas as features
"""

import yaml
from pathlib import Path
from typing import Dict, Any, Optional
import click
from datetime import datetime


class SpecManager:
    """Gerenciador de especificações"""
    
    def __init__(self, root_dir: Path = Path(".")):
        self.root_dir = root_dir
        self.specs_dir = root_dir / "specs"
        self.features_dir = self.specs_dir / "features"
        self.docs_dir = root_dir / "docs"
    
    def init_structure(self) -> None:
        """Inicializa estrutura de diretórios e arquivos base"""
        self.specs_dir.mkdir(exist_ok=True)
        self.features_dir.mkdir(exist_ok=True)
        self.docs_dir.mkdir(exist_ok=True)
        
        # Cria .gitkeep para manter diretórios no git
        (self.features_dir / ".gitkeep").touch()
        
        click.echo("✅ Estrutura de specs inicializada")
        click.echo(f"   📁 {self.specs_dir}")
        click.echo(f"   📁 {self.features_dir}")
        click.echo(f"   📁 {self.docs_dir}")
    
    def create_project_spec_template(self) -> Path:
        """Cria template de project.spec.yaml"""
        template = {
            'project': {
                'name': 'Nome do Projeto',
                'version': '1.0.0',
                'description': 'Descrição do projeto'
            },
            'context': {
                'domain': 'Domínio de negócio',
                'bounded_contexts': [
                    {
                        'name': 'Core',
                        'description': 'Contexto principal'
                    }
                ]
            },
            'tech_stack': {
                'frontend': 'Next.js + React',
                'backend': 'Python + FastAPI',
                'database': 'PostgreSQL + pgvector',
                'ai': 'LangChain + OpenAI'
            },
            'architecture': {
                'style': 'Clean Architecture',
                'principles': [
                    'SOLID',
                    'DRY com pragmatismo',
                    'Design Patterns quando agregam valor'
                ],
                'layers': [
                    {
                        'name': 'Domain',
                        'responsibility': 'Entidades, Value Objects, Regras de Negócio'
                    },
                    {
                        'name': 'Application',
                        'responsibility': 'Use Cases, DTOs, Interfaces'
                    },
                    {
                        'name': 'Infrastructure',
                        'responsibility': 'Repositories, External Services'
                    },
                    {
                        'name': 'Presentation',
                        'responsibility': 'Controllers, API Endpoints'
                    }
                ]
            },
            'conventions': {
                'naming': {
                    'classes': 'PascalCase',
                    'functions': 'snake_case (Python) / camelCase (TS)',
                    'constants': 'UPPER_SNAKE_CASE'
                },
                'file_organization': 'Por feature/bounded context',
                'testing': {
                    'unit_tests': 'Domain e Application layers',
                    'integration_tests': 'Infrastructure layer',
                    'coverage_target': '80%'
                }
            },
            'ai_context': {
                'code_style': 'Prefira clareza sobre concisão. Use type hints.',
                'design_guidelines': 'SOLID mandatório. DDD conceitual.',
                'refactoring_triggers': [
                    'Métodos com mais de 30 linhas',
                    'Classes com mais de 5 dependências'
                ]
            }
        }
        
        spec_path = self.specs_dir / "project.spec.yaml"
        with open(spec_path, 'w', encoding='utf-8') as f:
            yaml.dump(template, f, allow_unicode=True, sort_keys=False)
        
        return spec_path
    
    def create_feature_spec_template(self, feature_name: str) -> Path:
        """Cria template de feature spec"""
        template = {
            'feature': {
                'id': f'{feature_name.upper()}-001',
                'name': feature_name.replace('-', ' ').title(),
                'bounded_context': 'Core',
                'status': 'planning',
                'description': f'Descrição da feature {feature_name}'
            },
            'business_rules': [
                {
                    'id': 'BR-001',
                    'rule': 'Regra de negócio exemplo',
                    'validation': 'Como validar essa regra'
                }
            ],
            'domain_model': {
                'entities': [
                    {
                        'name': 'ExampleEntity',
                        'attributes': [
                            {
                                'name': 'id',
                                'type': 'UUID',
                                'required': True
                            }
                        ],
                        'behaviors': [
                            'example_method() -> Result'
                        ]
                    }
                ],
                'value_objects': [
                    {
                        'name': 'ExampleVO',
                        'validation': 'Validação do value object',
                        'immutable': True
                    }
                ]
            },
            'use_cases': [
                {
                    'name': 'ExampleUseCase',
                    'actor': 'User',
                    'input': [
                        {'param': 'string'}
                    ],
                    'output': [
                        {'result': 'string'}
                    ],
                    'flow': '1. Passo um\n2. Passo dois',
                    'exceptions': [
                        {'ExampleError': 'Descrição do erro'}
                    ]
                }
            ],
            'api_endpoints': [
                {
                    'method': 'POST',
                    'path': '/api/v1/example',
                    'description': 'Endpoint exemplo',
                    'request_body': {
                        'param': 'string'
                    },
                    'responses': {
                        200: {'result': 'success'},
                        400: {'error': 'validation error'}
                    }
                }
            ],
            'database': {
                'tables': [
                    {
                        'name': 'example_table',
                        'columns': [
                            {
                                'name': 'id',
                                'type': 'uuid',
                                'primary_key': True
                            }
                        ]
                    }
                ]
            },
            'tests': {
                'unit_tests': [
                    'test_example_entity_creation',
                    'test_example_use_case_success'
                ],
                'integration_tests': [
                    'test_example_endpoint_integration'
                ]
            },
            'dependencies': {
                'internal': [],
                'external': []
            },
            'ai_instructions': 'Instruções específicas para implementação desta feature.'
        }
        
        spec_path = self.features_dir / f"{feature_name}.spec.yaml"
        with open(spec_path, 'w', encoding='utf-8') as f:
            yaml.dump(template, f, allow_unicode=True, sort_keys=False, default_flow_style=False)
        
        return spec_path
    
    def validate_all_specs(self) -> bool:
        """Valida todas as specs"""
        all_valid = True
        
        # Valida project spec
        project_spec = self.specs_dir / "project.spec.yaml"
        if project_spec.exists():
            try:
                with open(project_spec, 'r', encoding='utf-8') as f:
                    yaml.safe_load(f)
                click.echo(f"✅ {project_spec.name} válido")
            except yaml.YAMLError as e:
                click.echo(f"❌ {project_spec.name} inválido: {e}")
                all_valid = False
        
        # Valida feature specs
        for spec_file in self.features_dir.glob("*.spec.yaml"):
            try:
                with open(spec_file, 'r', encoding='utf-8') as f:
                    spec = yaml.safe_load(f)
                
                # Validações básicas
                required_keys = ['feature', 'business_rules', 'use_cases']
                for key in required_keys:
                    if key not in spec:
                        raise ValueError(f"Missing required key: {key}")
                
                click.echo(f"✅ {spec_file.name} válido")
            except (yaml.YAMLError, ValueError) as e:
                click.echo(f"❌ {spec_file.name} inválido: {e}")
                all_valid = False
        
        return all_valid
    
    def list_features(self) -> None:
        """Lista todas as features"""
        features = []
        
        for spec_file in self.features_dir.glob("*.spec.yaml"):
            with open(spec_file, 'r', encoding='utf-8') as f:
                spec = yaml.safe_load(f)
            
            feature = spec.get('feature', {})
            features.append({
                'id': feature.get('id', 'N/A'),
                'name': feature.get('name', spec_file.stem),
                'status': feature.get('status', 'unknown'),
                'context': feature.get('bounded_context', 'N/A')
            })
        
        if not features:
            click.echo("Nenhuma feature encontrada")
            return
        
        click.echo("\n📋 Features do Projeto:\n")
        for feat in features:
            status_emoji = {
                'planning': '📝',
                'in_development': '🚧',
                'completed': '✅',
                'deprecated': '❌'
            }.get(feat['status'], '❓')
            
            click.echo(f"{status_emoji} [{feat['id']}] {feat['name']}")
            click.echo(f"   Contexto: {feat['context']} | Status: {feat['status']}\n")


# CLI Commands
@click.group()
def cli():
    """Spec Framework - Gerenciador de Especificações"""
    pass


@cli.command()
def init():
    """Inicializa estrutura de specs no projeto"""
    manager = SpecManager()
    manager.init_structure()
    
    if not (manager.specs_dir / "project.spec.yaml").exists():
        spec_path = manager.create_project_spec_template()
        click.echo(f"\n📝 Template criado: {spec_path}")
        click.echo("   Edite este arquivo com as informações do seu projeto")


@cli.command()
@click.argument('feature_name')
def new(feature_name: str):
    """Cria nova spec de feature"""
    manager = SpecManager()
    
    # Garante que nome está no formato correto
    feature_name = feature_name.lower().replace(' ', '-')
    
    spec_path = manager.create_feature_spec_template(feature_name)
    click.echo(f"✅ Feature spec criada: {spec_path}")
    click.echo(f"   Edite o arquivo para definir a especificação completa")


@cli.command()
def validate():
    """Valida todas as specs do projeto"""
    manager = SpecManager()
    
    click.echo("🔍 Validando especificações...\n")
    
    if manager.validate_all_specs():
        click.echo("\n✅ Todas as specs estão válidas!")
    else:
        click.echo("\n❌ Algumas specs contêm erros. Corrija-os antes de continuar.")


@cli.command()
def list():
    """Lista todas as features do projeto"""
    manager = SpecManager()
    manager.list_features()


@cli.command()
@click.option('--feature', '-f', help='Nome da feature específica (opcional)')
def docs(feature: Optional[str]):
    """Gera documentação a partir das specs"""
    from .spec_doc_generator import DocumentationGenerator, DocumentationConfig
    
    manager = SpecManager()
    
    config = DocumentationConfig(
        specs_dir=manager.specs_dir,
        output_dir=manager.docs_dir
    )
    
    generator = DocumentationGenerator(config)
    generator.generate_all()


@cli.command()
@click.argument('feature_name')
@click.option('--save', '-s', help='Salvar contexto em arquivo')
def context(feature_name: str, save: Optional[str]):
    """Gera contexto de IA para uma feature"""
    from .ai_context_builder import AIContextBuilder
    
    manager = SpecManager()
    builder = AIContextBuilder(manager.specs_dir)
    
    try:
        ctx = builder.build_feature_context(feature_name)
        
        if save:
            output_path = Path(save)
            builder.save_context_to_file(ctx, output_path)
            click.echo(f"✅ Contexto salvo em: {output_path}")
        else:
            click.echo(ctx)
    
    except FileNotFoundError as e:
        click.echo(f"❌ Erro: {e}")


if __name__ == '__main__':
    cli()
