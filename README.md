# guia-mosteiro-paraiso
# 🌿 Guia Virtual — Mosteiro do Paraíso (Agromonges)

> Um assistente inteligente desenvolvido em Python que apoia o turismo religioso, rural e agroecológico no Mosteiro do Paraíso (bairro do Patrimônio, Torrinha - SP), respondendo dúvidas de visitantes e sugerindo roteiros personalizados 24 horas por dia.

![Demonstração do Guia Virtual](assets/demo.png)
<!-- Dica: quando o projeto estiver rodando, tire um print da tela e salve em assets/demo.png -->

---

## 🎯 Sobre o Projeto

Localizado no bairro do Patrimônio, em **Torrinha (SP)**, o **Mosteiro do Paraíso** une vida contemplativa, hospitalidade e agricultura regenerativa (os *agromonges*). Muitas vezes, turistas e peregrinos deixam de visitar o local ou chegam sem preparo por falta de informações centralizadas.

Este projeto nasceu como uma iniciativa voluntária durante os meus estudos no **Bacharelado em Inteligência Artificial da Univesp** e no **Diaconato Permanente**, com o objetivo de facilitar o acesso à informação e fortalecer o turismo sustentável na região.

### Funcionalidades
- [x] Atendimento automatizado para dúvidas frequentes (horários, localização, o que levar e como chegar)
- [x] Geração de **roteiros personalizados de 1 dia** conforme o perfil do visitante (família, grupo de oração, ciclistas ou ecoturismo)
- [x] Base de conhecimento separada em arquivo próprio (`conhecimento.txt`) para facilitar a atualização das informações do mosteiro
- [ ] Incluir QR Code e áudio-guia para caminhadas contemplativas *(próxima melhoria)*
- [ ] Integrar informações de atrativos vizinhos (Torrinha, Brotas e Dois Córregos) *(próxima melhoria)*

---

## 🛠️ Tecnologias Utilizadas

- **Linguagem:** Python 3.10+
- **Interface Web:** [Streamlit](https://streamlit.io/)
- **Inteligência Artificial:** [Google Gemini API](https://ai.google.dev/) (`google-genai`)
- **Boas práticas:** `python-dotenv` (proteção da chave da API) e `.gitignore`

---

## 📂 Estrutura de Pastas

```text
guia-mosteiro-paraiso/
├── assets/
│   └── demo.png           # Print ou GIF da aplicação funcionando
├── .env.example           # Modelo de configuração da chave de API
├── .gitignore             # Impede o envio de arquivos sensíveis ao GitHub
├── app.py                 # Código principal da interface e lógica da IA
├── conhecimento.txt       # Informações reais do mosteiro (horários, regras, dicas)
├── requirements.txt       # Lista de bibliotecas necessárias
└── README.md              # Documentação do projeto
