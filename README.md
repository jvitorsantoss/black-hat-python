# 🐍 Black Hat Python — Estudos

Repositório de estudos baseado no livro **Black Hat Python: Programação Python para Hackers e Pentesters**, de Justin Seitz.

A ideia é simples: ler o livro capítulo por capítulo e implementar cada código e exercício por conta própria, organizando tudo em subpastas.

> ⚠️ **Aviso: projeto educacional**
>
> Este projeto existe **só para fins de estudo**. Tudo aqui deve ser executado apenas em laboratório próprio (máquinas virtuais, redes isoladas) ou em ambientes onde eu tenha **autorização explícita**.
> Usar estas técnicas contra sistemas de terceiros sem permissão é crime (no Brasil, por exemplo, a Lei 12.737/2012). Não me responsabilizo pelo mau uso do conteúdo.

---

## 🛠️ Ambiente

| Item | Versão / Ferramenta |
|------|---------------------|
| **Python** | `2.7.18` (fixado no arquivo `.python-version` via **pyenv**) |
| **IDE** | [Wing IDE](https://wingware.com/) |
| **Sistema** | Kali Linux |

### Por que Python 2.7?

Os códigos do livro foram escritos para **Python 2.7**. Para seguir os exemplos do jeito que estão no livro, sem ficar adaptando sintaxe (`print` sem parênteses, `raw_input`, `str`/`bytes` etc.), o projeto usa a versão **2.7.18**, a última do Python 2.

```bash
# conferir a versão ativa dentro da pasta do projeto
pyenv version     # 2.7.18 (set by .../BlackHat_Python/.python-version)
python --version  # Python 2.7.18
```

### Wing IDE

O livro recomenda a **Wing IDE** pelo depurador, que ajuda bastante a entender o que acontece em cada linha (pacotes, sockets, threads). Ela é a IDE usada neste projeto, configurada para usar o interpretador Python 2.7.18 do pyenv.

---

## 📚 Estrutura do projeto

Cada capítulo do livro tem a sua própria pasta:

```
BlackHat_Python/
├── .python-version
├── README.md
├── cap02_redes_o_basico/
├── cap03_redes_sockets_brutos_e_sniffing/
├── cap04_dominando_a_rede_com_scapy/
├── cap05_web_hacking/
├── cap06_estendendo_o_burp_proxy/
├── cap07_cavalo_de_troia_com_github/
├── cap08_tarefas_comuns_trojans_windows/
├── cap09_automacao_com_com_ie/
├── cap10_escalacao_de_privilegios/
└── cap11_automatizando_estrategias_forenses/
```

> O Capítulo 1 (configuração do ambiente Python) não tem pasta: ele corresponde à seção **Ambiente** acima.

---

## 🗺️ Roteiro de estudos

| Cap. | Tema | Pasta | Status |
|:----:|------|-------|:------:|
| 2 | **Redes: o básico.** Clientes TCP/UDP, servidor TCP, substituto do netcat, proxy TCP, SSH com Paramiko | `cap02_redes_o_basico/` | ⬜ |
| 3 | **Redes: sockets brutos e sniffing.** Sniffer, decodificação das camadas IP e ICMP, scanner de hosts | `cap03_redes_sockets_brutos_e_sniffing/` | ⬜ |
| 4 | **Dominando a rede com a Scapy.** Roubo de credenciais de e-mail, ARP poisoning, processamento de PCAP | `cap04_dominando_a_rede_com_scapy/` | ⬜ |
| 5 | **Web hacking.** urllib2, mapeamento de aplicações, força bruta em diretórios e formulários | `cap05_web_hacking/` | ⬜ |
| 6 | **Estendendo o Burp Proxy.** Fuzzer em Burp, integração com Bing, geração de wordlists | `cap06_estendendo_o_burp_proxy/` | ⬜ |
| 7 | **Comando e controle com o GitHub.** Trojan que usa um repositório GitHub como C2 | `cap07_cavalo_de_troia_com_github/` | ⬜ |
| 8 | **Tarefas comuns de trojans no Windows.** Keylogger, screenshots, execução de shellcode, detecção de sandbox | `cap08_tarefas_comuns_trojans_windows/` | ⬜ |
| 9 | **Diversão com o Internet Explorer.** Automação COM com o IE e exfiltração de dados | `cap09_automacao_com_com_ie/` | ⬜ |
| 10 | **Escalação de privilégios no Windows.** Monitoramento de processos e arquivos, injeção de código | `cap10_escalacao_de_privilegios/` | ⬜ |
| 11 | **Automatizando estratégias forenses ofensivas.** Volatility, hashes, injeção direta de código | `cap11_automatizando_estrategias_forenses/` | ⬜ |

**Legenda:** ⬜ não iniciado · 🟨 em andamento · ✅ concluído

### 🔁 Sobre os capítulos 2 e 3

Já estudei o conteúdo dos capítulos **2 (Redes: o básico)** e **3 (Sockets)** no meu projeto da **Solyd**. Mesmo assim, vou refazer os dois aqui, seguindo o livro, para fixar melhor o assunto. Redes e sockets são a base de quase tudo que vem depois.

---

## 🚀 Como usar

```bash
git clone <url-deste-repositorio>
cd BlackHat_Python

# instalar o Python 2.7.18 com pyenv (caso ainda não tenha)
pyenv install 2.7.18

# entrar em um capítulo e executar um script
cd cap02_redes_o_basico
python nome_do_script.py
```

Alguns capítulos precisam de bibliotecas extras (por exemplo `paramiko`, `scapy`, `pywin32`, `volatility`). As dependências de cada capítulo vão ficar anotadas dentro da pasta dele.

Os capítulos **8, 9 e 10** são voltados para **Windows** e devem ser feitos em uma VM Windows de laboratório.

---

## 📖 Referência

- SEITZ, Justin. *Black Hat Python: Programação Python para Hackers e Pentesters*. São Paulo: Novatec, 2015.
