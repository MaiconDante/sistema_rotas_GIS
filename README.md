# 🌎 Sistema Rotas GIS - Geographic Information System

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-green)
![Folium](https://img.shields.io/badge/Folium-Maps-brightgreen)
![Geopy](https://img.shields.io/badge/Geopy-Geolocation-orange)
![ReportLab](https://img.shields.io/badge/ReportLab-PDF-red)

---

## 📸 Preview do Sistema

![Preview do Sistema](docs/preview.png)

---

## 📌 Sobre o Projeto

O **Sistema Rotas GIS (Geographic Information System)** é uma aplicação web desenvolvida em Python com Flask para cálculo de distâncias geodésicas entre cidades brasileiras.

O sistema permite localizar cidades, calcular distâncias geográficas geodésicas, visualizar rotas em mapas interativos e gerar relatórios em PDF contendo todas as informações necessárias para documentação de deslocamentos.

Foi desenvolvido com foco em **Oficiais de Justiça**, profissionais da área pública, logística e usuários que necessitam comprovar trajetos entre municípios para sua diligências de forma rápida, organizada e confiável.

---

## ✨ Funcionalidades

### 🌍 Geolocalização de Cidades
- Localização automática utilizando Geopy e OpenStreetMap.
- Busca por cidade e estado.

### 📏 Cálculo de Distância
- Distância geodésica real entre dois pontos.
- Resultado em quilômetros (KM).

### 🗺️ Mapa Interativo
- Exibição da origem.
- Exibição do destino.
- Linha geográfica entre os pontos.
- Ajuste automático de zoom.

### 📄 Geração de Relatório PDF
- Nome do Oficial de Justiça.
- Cidade de origem.
- Cidade de destino.
- Distância calculada.
- Mapa da rota.
- Layout profissional.

### ⚡ Tela de Carregamento
- Exibição de mensagem de processamento durante geração do PDF.
- Melhor experiência para o usuário.

### 🎨 Interface Moderna
- Bootstrap 5.
- Layout responsivo.
- Ícones Bootstrap.
- Navegação intuitiva.

---

## 🛠️ Tecnologias Utilizadas

### Backend
- Python
- Flask

### Geolocalização
- Geopy
- Nominatim (OpenStreetMap)

### Mapas
- Folium

### Relatórios
- ReportLab

### Captura do Mapa
- Selenium
- ChromeDriver Manager

### Frontend
- HTML5
- CSS3
- Bootstrap 5
- JavaScript

---

## 📂 Estrutura do Projeto

```plaintext
Sistema_Rotas_GIS/
│
├── app/
│   │
│   ├── routes/
│   │   └── main_routes.py
│   │
│   ├── templates/
│   │   ├── base.html
│   │   ├── index.html
│   │   └── loading_pdf.html
│   │
│   ├── static/
│   │   ├── img/
│   │   └── maps/
│   │
│   └── utils/
│       ├── geo.py
│       └── estados.py
│
├── run.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Instalação

### 1. Clonar o Repositório

```bash
git clone https://github.com/MaiconDante/sistema-rotas-gis.git
```

```bash
cd sistema-rotas-gis
```

---

### 2. Criar Ambiente Virtual

Windows:

```bash
python -m venv venv
```

Ativar:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
python3 -m venv venv
```

```bash
source venv/bin/activate
```

---

### 3. Instalar Dependências

```bash
pip install -r requirements.txt
```

---

### 4. Executar o Sistema

```bash
python run.py
```

Abrir:

```text
http://127.0.0.1:5000
```

---

## 📦 Dependências

```txt
Flask
geopy
folium
reportlab
selenium
webdriver-manager
```

Ou:

```bash
pip install flask geopy folium reportlab selenium webdriver-manager
```

---

## 📄 Relatório PDF

O sistema gera automaticamente um relatório contendo:

- Oficial de Justiça;
- Cidade de origem;
- Cidade de destino;
- Distância calculada;
- Mapa geográfico;
- Layout profissional.

### Exemplo do nome gerado

```text
Rota GIS - João da Silva.pdf
```

---

## 🖥️ Gerando Executável

Instalar PyInstaller:

```bash
pip install pyinstaller
```

Gerar executável:

```bash
pyinstaller run.py --onedir
```

Para aplicações Flask recomenda-se:

```bash
pyinstaller run.py ^
--onedir ^
--add-data "app/templates;app/templates" ^
--add-data "app/static;app/static"
```

---

## 🎯 Objetivo

Automatizar o cálculo de distâncias geográficas geodésicas e a geração de relatórios técnicos para auxiliar profissionais que necessitam registrar deslocamentos entre municípios brasileiros.

---

## 👨‍💻 Autor

**Maicon Dante**

Técnico Residente Pleno  
Desenvolvedor Python

GitHub:
https://github.com/MaiconDante

---

## 📜 Licença

Este projeto está licenciado sob a Licença MIT.

Você pode utilizar, modificar e distribuir livremente este projeto conforme os termos da licença.

---

⭐ Se este projeto foi útil para você, considere deixar uma estrela no repositório.