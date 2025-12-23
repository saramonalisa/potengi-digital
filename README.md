<img src="static/assets/img/logo.svg" width="300" height="150">

# Sobre o Projeto — Potengi Digital

O **Potengi Digital** é uma plataforma desenvolvida como projeto de extensão do  
**Instituto Federal de Educação, Ciência e Tecnologia do Rio Grande do Norte – Campus São Paulo do Potengi**.

Seu objetivo é aproximar a formação técnica do mercado de trabalho, conectando alunos e ex-alunos do curso Técnico em Informática para Internet às empresas e instituições parceiras da região do Potengi.

Além da divulgação de vagas de estágio e jovem aprendiz, a plataforma fortalece a visibilidade do curso, contribui para a inserção profissional dos estudantes egressos e apoia o desenvolvimento socioeconômico local por meio da tecnologia.

---

## Funcionalidades

- Cadastro e autenticação de diferentes perfis (alunos, ex-alunos, empresas e coordenação).  
- Aprovação de empresas e validação de vagas pela Coordenação de Extensão.  
- Publicação e gerenciamento de vagas de estágio e jovem aprendiz.  
- Pesquisa e filtros de oportunidades por curso, área e localização.  
- Interface responsiva e moderna, adaptada a dispositivos móveis.  

---

## Tecnologias Utilizadas

[![SkillIcons](https://skillicons.dev/icons?i=js,py,html,css,django,bootstrap)](https://skillicons.dev)

---

## Equipe do Projeto

### **Discentes Desenvolvedores**
* [Clara Souza](https://github.com/clarasouzas)
* [Elayne Fernandes](https://github.com/elaynefernandes)
* [Joice Leilhany](https://github.com/jleilhany)
* [Sara Carlos](https://github.com/saramonalisa)

### **Orientadora**
* Prof.ª Fernanda Lígia

> Este repositório faz parte do Projeto de Extensão **Potengi Digital**, alinhado ao PDI do IFRN e aos Objetivos de Desenvolvimento Sustentável (ODS 4, 8 e 9).

---

## Rodando o Projeto
Siga as instruções abaixo para configurar o ambiente do projeto após clonar o repositório.

---

### 1. Criando e Ativando o Ambiente Virtual
```bash
python -m venv venv  
venv\Scripts\Activate.ps1
```

### 2. Instalando as Dependências
```bash
pip install -r requirements.txt  
```

### 3. Criando as Variáveis de Ambiente
O projeto utiliza variáveis de ambiente para armazenar chaves sensíveis, como a **SECRET_KEY** do Django e credenciais de autenticação externa.

Execute o script abaixo para gerar automaticamente o arquivo `.env`:

```bash
python scripts/env_gen.py
```

Esse comando irá:

* Gerar uma **SECRET_KEY** segura automaticamente.
* Criar o arquivo `.env` na raiz do projeto.

### IMPORTANTE: Para integrar a Autenticação via Suap e Google no sistema, siga as instruções abaixo:
<details>
  <summary><strong>Instruções para Configuração do SUAP OAuth2</strong></summary>

1. **Acesse o painel de administração do SUAP:**

   Abra o seguinte link no seu navegador:
   [https://suap.ifrn.edu.br/admin/api/aplicacaooauth2/](https://suap.ifrn.edu.br/admin/api/aplicacaooauth2/)

2. **Crie uma nova Aplicação OAuth2:**

   Clique em **“Adicionar nova aplicação OAuth2”** ou **“Criar Aplicação”**.

   Preencha os campos da seguinte maneira:

   * **Nome**: LinkIF
   * **Cliente tipo**: Confidencial
   * **Tipo de autorização**: Authorization Code
   * **URI de redirecionamento**:

     ```
     http://localhost:8000/accounts/suap/login/callback/
     http://127.0.0.1:8000/accounts/suap/login/callback/
     ```

3. **Copie o Client ID e o Client Secret gerados:**

   Após criar a aplicação, o SUAP irá gerar um **Client ID** e um **Client Secret**. Copie esses valores e mantenha-os em segurança.

4. **Adicione as variáveis ao arquivo `.env`:**

   Abra o arquivo `.env` na raiz do seu projeto e adicione as seguintes linhas:

   ```
   SUAP_CLIENT_ID=<seu_client_id>
   SUAP_CLIENT_SECRET=<seu_client_secret>
   ```

   Substitua `<seu_client_id>` e `<seu_client_secret>` pelos valores que você copiou do SUAP.

</details>

<details>
  <summary><strong>Instruções para Configuração do Google OAuth2</strong></summary>

1. **Acesse o Google Cloud Console:**

   Vá para o [Google Cloud Console](https://console.cloud.google.com/).

2. **Crie um novo projeto:**

   Se você ainda não tiver um projeto, crie um novo.

3. **Ative a API de Autenticação OAuth:**

   No painel de navegação à esquerda, vá até **API & Services > Library**. Pesquise por **Google Identity Platform** ou **Google+ API** e ative a API.

4. **Crie credenciais OAuth 2.0:**

   * Vá até **API & Services > Credentials**.
   * Clique em **Create Credentials** e escolha **OAuth 2.0 Client ID**.
   * Preencha os campos:

     * **Tipo de aplicativo**: Web application
     * **Nome**: LinkIF
     * **URI de redirecionamento**:

       ```
       http://localhost:8000/accounts/google/login/callback/
       http://127.0.0.1:8000/accounts/google/login/callback/
       ```

5. **Copie o Client ID e o Client Secret gerados:**

   Após criar, o Google gerará o **Client ID** e o **Client Secret**. Copie esses valores.

6. **Adicione as variáveis ao arquivo `.env`:**

   No arquivo `.env`, adicione as seguintes linhas:

   ```
   GOOGLE_CLIENT_ID=<seu_client_id_google>
   GOOGLE_CLIENT_SECRET=<seu_client_secret_google>
   ```

   Substitua `<seu_client_id_google>` e `<seu_client_secret_google>` pelos valores que você obteve no Google.

</details>

### Testando a Configuração

1. **Certifique-se de que o arquivo `.env` esteja correto** com as variáveis `SUAP_CLIENT_ID`, `SUAP_CLIENT_SECRET`, `GOOGLE_CLIENT_ID`, e `GOOGLE_CLIENT_SECRET`.

2. **Acessando as rotas de login:**

   Para o **SUAP**, a URL de redirecionamento é:

   ```
   http://127.0.0.1:8000/accounts/suap/login/
   ```

   Para o **Google**, a URL de redirecionamento é:

   ```
   http://127.0.0.1:8000/accounts/google/login/
   ```

### 4. Aplicando as Migrações

Execute o comando para aplicar as migrações:

```bash
python manage.py migrate  
```

### 5. Criando um Superusuário

Para criar um superusuário, use o comando:

```bash
python manage.py createsuperuser  
```

Siga as instruções e defina um nome de usuário, e-mail e senha.

### 6. Executando o Servidor

Execute o servidor com:

```bash
python manage.py runserver  
```

### 7. Acessando o Django Admin

Abra o navegador e acesse o Django Admin:

```
http://127.0.0.1:8000/admin/
```

### IMPORTANTE: Para que a Autenticaçao via Google funcione, siga o passo a passo:

<details>
  <summary><strong>Instruções para Cadastrar o Google como Social App</strong></summary>

1. **Acesse o Django Admin**

   Vá para a URL de administração do Django:

   ```
   http://127.0.0.1:8000/admin/
   ```

2. **Faça login com o superusuário**.

3. **Adicione uma nova aplicação com o provedor Google**:

   * No Django Admin, vá para **Social Applications**.

   * Clique em **Adicionar Social Application**.

   * Preencha os campos obrigatórios:

     * **Nome**: Google OAuth2
     * **Site**: Selecione o site configurado no Django Admin (geralmente o único site disponível).
     * **Client ID**: Insira o **Client ID** do Google.
     * **Secret Key**: Insira o **Client Secret** do Google.

   * Salve a aplicação.

Agora, sua aplicação Django está configurada para permitir login via **Google**. O Google OAuth2 estará disponível para os usuários que acessarem o link de login social.

</details>

### 8. Acessando o Sistema

Abra o navegador e acesse:

```
http://127.0.0.1:8000/
```

Cadastre um perfil ou faça login.

Agora o **LinkIF** está pronto para ser utilizado!
