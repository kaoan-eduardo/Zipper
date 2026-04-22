<p align="center">
  <img src="icone.ico" width="80"/>
</p>

<h1 align="center">📦 Zipper</h1>

<p align="center">
  Compactação inteligente de pastas com envio automatizado para Google Drive
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue"/>
  <img src="https://img.shields.io/badge/Status-Ativo-green"/>
  <img src="https://img.shields.io/badge/Desktop-App-orange"/>
</p>

---

## 🚀 Sobre o projeto

O **Zipper** é uma aplicação desktop desenvolvida em Python com interface gráfica (Tkinter) que permite:

- Compactar pastas em formato `.zip`
- Acompanhar o progresso em tempo real
- Estimar tempo restante da operação
- Validar a integridade do arquivo compactado
- Enviar automaticamente o arquivo para o Google Drive (via pasta sincronizada)

O foco do projeto é **leveza, confiabilidade e automação**.

---

## 💡 Problema resolvido

Este projeto foi desenvolvido para automatizar processos de compactação e envio de arquivos, reduzindo erros humanos e garantindo a integridade dos dados durante transferências.

Cenários onde o Zipper se destaca:

- Backup de dados críticos
- Envio de levantamentos técnicos
- Organização e arquivamento automatizado

---

## 🎯 Funcionalidades

### 📦 Compactação
- Seleção de pasta para compactação
- Geração automática do nome no formato:
```
ANO_MES_DIA.zip
```
- Compactação por blocos (baixo consumo de memória)
- Barra de progresso baseada em **tamanho real (bytes)**

---

### ⏱️ Monitoramento em tempo real
- Percentual de progresso
- Quantidade de dados processados
- Estimativa de tempo restante
- Tempo total da operação ao final

---

### ✅ Validação
- Verificação automática de integridade do arquivo ZIP
- Geração de hash SHA-256
- Comparação entre arquivo original e enviado ao Drive
---

### ☁️ Integração com Google Drive
- Seleção de pasta sincronizada do Drive
- Upload automático após compactação
- Barra de progresso do envio
- Estimativa de tempo restante do upload

> ⚠️ O upload funciona via pasta local do Google Drive instalada no sistema.

---

### 🔒 Segurança e estabilidade
- Bloqueio de ações durante:
  - Compactação
  - Upload
- Prevenção de execução simultânea
- Evita corrupção de dados

---

## 🧠 Diferencial técnico

O Zipper utiliza **streaming de arquivos**:

```bash
bloco = origem.read(1024 * 1024)
```

Isso garante:

- ✔️ baixo uso de memória
- ✔️ estabilidade com arquivos grandes
- ✔️ melhor controle de progresso

## 🖥️ Interface
- Interface simples e direta
- Feedback visual completo
- Mensagens claras para o usuário
- Experiência próxima a ferramentas profissionais


## 🛠️ Tecnologias utilizadas
- Python 3
- Tkinter (interface gráfica)
- Zipfile (compressão)
- Threading (processos paralelos)

---

## 📦 Como executar
▶️ Rodar via Python
```bash
python main.py
```

### 🧱 Gerar executável (.exe)
```bash
pyinstaller --onefile --noconsole --name Zipper --icon=icone.ico --add-data "icone.ico;." main.py
```
---
## 🧠 Arquitetura do projeto

O projeto segue uma arquitetura **em camadas**, separando responsabilidades para facilitar manutenção, escalabilidade e organização.


### 📁 Estrutura

```
Zipper/
├── main.py
├── ui/
│ └── app.py
├── services/
│ ├── zip_service.py
│ ├── drive_service.py
│ └── checksum_service.py
├── utils/
│ ├── formatters.py
│ └── paths.py
├── icone.ico
├── README.md
```

---

### 🧩 Camadas

#### 🎨 UI (Interface)
Responsável por:
- Interface gráfica (Tkinter)
- Interação com o usuário
- Atualização de progresso
- Mensagens e feedback

📄 `ui/app.py`

---

#### ⚙️ Services (Regras de negócio)
Responsável por:
- Compactação de arquivos
- Upload para o Drive
- Geração e verificação de checksum (SHA-256)

📄 `services/`

---

#### 🧰 Utils (Utilidades)
Responsável por:
- Formatação de tempo e tamanho
- Funções auxiliares reutilizáveis

📄 `utils/`

---

### 🎯 Benefícios dessa arquitetura

- ✔️ Código organizado e modular  
- ✔️ Fácil manutenção  
- ✔️ Baixo acoplamento  
- ✔️ Facilidade para adicionar novas features

---

## 🧠 Decisões técnicas

Durante o desenvolvimento do Zipper, algumas decisões foram tomadas com foco em **segurança, desempenho e experiência do usuário**.

---

### 📦 Compactação com streaming

A leitura dos arquivos é feita em blocos:

```python
bloco = origem.read(1024 * 1024)
```

Motivo:

- Evitar alto consumo de memória
- Permitir trabalhar com arquivos grandes
- Garantir estabilidade do sistema

### 🔄 Execução em thread separada

A compactação e o upload são executados em threads:

Motivo:

- Evitar travamento da interface (Tkinter)
- Melhor experiência do usuário
- Permitir atualização em tempo real da barra de progresso

### 🔒 Escrita sequencial (sem paralelismo)

A compactação do ZIP é feita de forma sequencial.

Motivo:

- Evitar corrupção do arquivo ZIP
- Garantir integridade dos dados
- Simplificar controle de fluxo

>Prioridade: confiabilidade > velocidade

### 🧪 Validação com SHA-256

Após a compactação e o envio, é gerado um hash SHA-256:

Motivo:

- Garantir integridade do arquivo
- Detectar qualquer alteração ou corrupção
- Validar se o arquivo enviado ao Drive é idêntico ao original

### ⛔ Cancelamento controlado

O cancelamento da compactação é feito via flag de controle:

Motivo:

- Evitar interrupção abrupta da thread
- Prevenir corrupção do ZIP
- Permitir limpeza segura do arquivo incompleto

### 🧱 Arquitetura em camadas

O projeto foi dividido em:

- UI
- Services
- Utils

Motivo:

- Separação de responsabilidades
- Facilidade de manutenção
- Escalabilidade do projeto

### 💾 Uso de pasta sincronizada do Google Drive

O envio é feito via cópia para pasta local sincronizada.

Motivo:

- Evitar complexidade de integração com API
- Maior simplicidade e confiabilidade
- Independência de autenticação externa

### 🎯 Resumo

As decisões foram tomadas priorizando:

✔️ Integridade dos dados
✔️ Estabilidade da aplicação
✔️ Simplicidade da solução
✔️ Experiência do usuário

---

## 📊 Comparação com ferramentas tradicionais

| Característica     | Zipper     | WinRAR       |
| ------------------ | ---------- | ------------ |
| Consumo de memória | 🟢 Baixo   | 🔴 Alto      |
| Automação          | 🟢 Alta    | 🟡 Média     |
| Interface          | 🟢 Simples | 🔵 Completa  |
| Compressão máxima  | 🟡 Boa     | 🟢 Excelente |

## ⚠️ Limitações
- Utiliza formato .zip (não .rar ou .7z)
- Compressão focada em estabilidade, não máxima redução
- Upload depende da pasta sincronizada do Google Drive instalada no sistema

## 🔮 Melhorias futuras
- Histórico de compressões
- Seleção de nível de compressão
- Logs detalhados
- Integração direta com API do Google Drive
- Multithreading na compactação

## 👨‍💻 Autor

**Kaoan Matos**

- 💼 [LinkedIn](https://www.linkedin.com/in/kaoan-matos-a2a797244/)
- 💻 [GitHub](https://github.com/kaoan-eduardo)

### 📄 Licença

Este projeto é de uso acadêmico e pessoal.
