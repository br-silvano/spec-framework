# Feature: User Authentication

**ID:** USER-AUTHENTICATION-001  
**Bounded Context:** Users  
**Status:** in_development

## Descrição

Sistema de autenticação completo com registro, login, verificação de email e recuperação de senha

## Regras de Negócio

### BR-001: Email deve ser único

**Validação:** Validação no domínio + constraint DB

### BR-002: Senha deve cumprir política de segurança (mín. 12 caracteres, maiúscula, minúscula, dígito, símbolo)

**Validação:** Validação de domínio + medidor de força

### BR-003: Bloqueio temporário após 5 tentativas falhas de login por 15 minutos

**Validação:** Contador de tentativas + janela temporal

### BR-004: Token de sessão expira em 60 minutos; refresh permitido até 7 dias

**Validação:** Validação de expiração no middleware

## Modelo de Domínio

### Entidades

#### User

**Atributos:**

- `id`: UUID (obrigatório)
- `email`: string (obrigatório)
- `password_hash`: string (obrigatório)
- `email_verified`: boolean (obrigatório)
- `failed_attempts`: integer (obrigatório)
- `created_at`: datetime (obrigatório)

**Comportamentos:**

- `{'authenticate(password': 'str) -> bool'}`
- `mark_email_verified() -> None`
- `increment_failed_attempts() -> None`
- `reset_failed_attempts() -> None`

#### Session

**Atributos:**

- `id`: UUID (obrigatório)
- `user_id`: UUID (obrigatório)
- `token`: string (obrigatório)
- `refresh_token`: string (obrigatório)
- `expires_at`: datetime (obrigatório)

**Comportamentos:**

- `is_expired() -> bool`

### Value Objects

#### Email

- Validação: Regex RFC 5322
- Imutável: Sim

#### Password

- Validação: Mínimo 12 caracteres, complexidade obrigatória
- Imutável: Sim

#### AuthToken

- Validação: Formato JWT assinado (HS256)
- Imutável: Sim

## Casos de Uso

### RegisterUser

**Ator:** Anonymous User

**Input:**

- `param`: email
- `param`: password

**Output:**

- `result`: bool

**Fluxo:**

1. Validar e normalizar email. 2. Validar política de senha. 3. Verificar unicidade de email. 4. Hash da senha e persistência do usuário. 5. Enviar email de verificação.

**Exceções:**

- `EmailAlreadyExistsError`: Email já cadastrado
- `WeakPasswordError`: Senha não atende política

### LoginUser

**Ator:** Anonymous User

**Input:**

- `param`: email
- `param`: password

**Output:**

- `result`: bool

**Fluxo:**

1. Buscar usuário por email. 2. Verificar bloqueio por tentativas. 3. Comparar hash de senha. 4. Resetar tentativas e emitir tokens. 5. Registrar sessão.

**Exceções:**

- `InvalidCredentialsError`: Credenciais inválidas
- `AccountLockedError`: Conta temporariamente bloqueada

### RefreshToken

**Ator:** Authenticated User

**Input:**

- `param`: refresh_token

**Output:**

- `result`: bool

**Fluxo:**

1. Validar refresh token. 2. Emitir novo access token. 3. Atualizar sessão.

**Exceções:**

- `InvalidTokenError`: Token inválido ou expirado

### RequestPasswordReset

**Ator:** Anonymous User

**Input:**

- `param`: email

**Output:**

- `result`: bool

**Fluxo:**

1. Validar email. 2. Gerar token de reset. 3. Enviar email com instruções.

**Exceções:**

- `EmailNotFoundError`: Email não encontrado

### ConfirmEmail

**Ator:** Anonymous User

**Input:**

- `param`: token

**Output:**

- `result`: bool

**Fluxo:**

1. Validar token de verificação. 2. Marcar usuário como verificado.

**Exceções:**

- `InvalidTokenError`: Token inválido ou expirado

## API Endpoints

### `POST /api/v1/register`

Endpoint de registro de usuário

**Request Body:**
```json
email: string
password: string
```

**Responses:**

**201:**
```json
result: created
```

**400:**
```json
error: validation error
```

### `POST /api/v1/login`

Autentica usuário e retorna tokens

**Request Body:**
```json
email: string
password: string
```

**Responses:**

**200:**
```json
access_token: jwt
```

**401:**
```json
error: invalid credentials
```

### `POST /api/v1/token/refresh`

Atualiza access token usando refresh token

**Request Body:**
```json
refresh_token: jwt
```

**Responses:**

**200:**
```json
access_token: jwt
```

**401:**
```json
error: invalid token
```

### `POST /api/v1/password/reset/request`

Solicita reset de senha

**Request Body:**
```json
email: string
```

**Responses:**

**200:**
```json
result: sent
```

**404:**
```json
error: email not found
```

### `POST /api/v1/email/confirm`

Confirma email do usuário

**Request Body:**
```json
token: string
```

**Responses:**

**200:**
```json
result: verified
```

**400:**
```json
error: invalid token
```

## Database Schema

### Tabela: `users`

| Coluna | Tipo | Constraints |
|--------|------|-------------|
| id | uuid | PK |
| email | varchar(255) | UNIQUE |
| password_hash | varchar(255) | - |
| email_verified | boolean | - |
| failed_attempts | integer | - |
| created_at | timestamp | - |

### Tabela: `sessions`

| Coluna | Tipo | Constraints |
|--------|------|-------------|
| id | uuid | PK |
| user_id | uuid | - |
| token | text | - |
| refresh_token | text | - |
| expires_at | timestamp | - |

## Testes

### Testes Unitários

- test_user_entity_creation
- test_password_policy_validation
- test_successful_login_resets_failed_attempts
- test_account_lock_after_failed_attempts
- test_refresh_token_flow

### Testes de Integração

- test_register_endpoint_creates_user
- test_login_endpoint_returns_tokens
- test_refresh_endpoint_renews_access_token
- test_confirm_email_endpoint_marks_verified

## Dependências

**Externas:**

- bcrypt
- pyjwt

---

*Documentação gerada automaticamente em 2025-11-16 08:04:53*
