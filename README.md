# 🔎 Monitor de Rede com Python

Script em Python para testar conectividade de hosts, analisar latência, detectar perda de pacotes e gerar alertas automaticamente.

---

## 🚀 O que esse projeto faz

* Testa conectividade usando `ping`
* Funciona em **Linux e Windows**
* Extrai:

  * Latência
  * Perda de pacotes
  * RTT médio
* Mostra status:

  * ONLINE ✅
  * OFFLINE ❌
* Gera alertas automáticos:

  * 🚨 Host offline
  * ⚠️ Alta latência
  * ⚠️ Perda de pacotes
* Salva resultados em `.csv`

---

## 🧠 Tecnologias usadas

* Python
* subprocess
* platform
* manipulação de strings
* arquivos (CSV)

---

## 📁 Estrutura do projeto

```
monitor_rede/
├── monitor_ping.py
├── README.md
```

---

## ▶️ Como executar

```bash
python3 monitor_ping.py
```

Digite um host ou IP:

```
Digite um host ou 'sair': 8.8.8.8
```

---

## 📊 Exemplo de saída

```
Host: 8.8.8.8
Status: ONLINE ✅
Latência: 7.45 ms
Perda: 0%
RTT médio: 9.32 ms
```

---

## 🚨 Exemplo de alerta

```
Host: 192.0.2.1
Status: OFFLINE ❌
🚨 ALERTA: 192.0.2.1 está OFFLINE
```

---

## 📝 Observações

* O arquivo `resultado.csv` é gerado automaticamente
* Ideal para testes de rede e estudo de automação

---

## 🎯 Próximos passos

* Monitoramento contínuo
* Execução em paralelo (threads)
* Integração com ferramentas de segurança
* Dashboard de resultados

---

## 💡 Objetivo

Projeto criado para prática de:

* Python + Redes
* Automação
* Análise de saída de comandos
* Lógica de monitoramento

---

## 👨‍💻 Autor

Duany Kethellyn da Silva Rocker
