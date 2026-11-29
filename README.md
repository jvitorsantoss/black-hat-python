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

## 🗺️ Roteiro de estudos

| Cap. | Tema | Status |
|:----:|------|:------:|
| 2 | **Redes: o básico.** Clientes TCP/UDP, servidor TCP, substituto do netcat, proxy TCP, SSH com Paramiko | ⬜ |
| 3 | **Redes: sockets brutos e sniffing.** Sniffer, decodificação das camadas IP e ICMP, scanner de hosts | ⬜ |
| 4 | **Dominando a rede com a Scapy.** Roubo de credenciais de e-mail, ARP poisoning, processamento de PCAP | ⬜ |
| 5 | **Web hacking.** urllib2, mapeamento de aplicações, força bruta em diretórios e formulários | ⬜ |
| 6 | **Estendendo o Burp Proxy.** Fuzzer em Burp, integração com Bing, geração de wordlists | ⬜ |
| 7 | **Comando e controle com o GitHub.** Trojan que usa um repositório GitHub como C2 | ⬜ |
| 8 | **Tarefas comuns de trojans no Windows.** Keylogger, screenshots, execução de shellcode, detecção de sandbox | ⬜ |
| 9 | **Diversão com o Internet Explorer.** Automação COM com o IE e exfiltração de dados | ⬜ |
| 10 | **Escalação de privilégios no Windows.** Monitoramento de processos e arquivos, injeção de código | ⬜ |
| 11 | **Automatizando estratégias forenses ofensivas.** Volatility, hashes, injeção direta de código | ⬜ |

**Legenda:** ⬜ não iniciado · 🟨 em andamento · ✅ concluído

### 🔁 Sobre os capítulos 2 e 3

Já estudei o conteúdo dos capítulos **2 (Redes: o básico)** e **3 (Sockets)** no meu projeto da **Solyd**. Mesmo assim, vou refazer os dois aqui, seguindo o livro, para fixar melhor o assunto. Redes e sockets são a base de quase tudo que vem depois.

---

## 🚀 Como usar

```bash
git clone https://github.com/jvitorsantoss/black-hat-python.git
cd black-hat-python

# instalar o Python 2.7.18 com pyenv (caso ainda não tenha)
pyenv install 2.7.18
```

Alguns capítulos precisam de bibliotecas extras (por exemplo `paramiko`, `scapy`, `pywin32`, `volatility`). As dependências de cada capítulo serão anotadas conforme os estudos avançarem.

Os capítulos **8, 9 e 10** são voltados para **Windows** e devem ser feitos em uma VM Windows de laboratório.

---

## 📖 Referência

- SEITZ, Justin. *Black Hat Python: Programação Python para Hackers e Pentesters*. São Paulo: Novatec, 2015.
