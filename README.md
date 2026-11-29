# TelaAzul

O TelaAzul reúne em um único programa três projetos de scripts que mantive separadamente em outros repositórios meus no GitHub: expansão de arquivos, abertura repetida de janelas do Edge e estresse de memória. Este repositório centraliza esses componentes; eles não foram originalmente criados aqui.

O projeto não tem relação com o VirusTotal e não envia arquivos nem consulta a API desse serviço.

> [!CAUTION]
> Os programas incluem loops sem limite, tentativas de ocupar espaço em disco, consumo crescente de memória, criação de processos e alteração da inicialização do Windows. Executá-los pode travar o computador, preencher o disco ou deixar processos ativos. Este README descreve o comportamento do código; não é uma recomendação para executá-lo. Não use esses programas em seu computador de uso diário ou em sistemas de terceiros.

## Estrutura

- `scripts/tela_azul.py`: programa principal que coordena os componentes.
- `scripts/compress_decompress.py`: componente de expansão de arquivo.
- `scripts/tab_open.py`: componente que solicita repetidamente novas janelas do Microsoft Edge.
- `scripts/ram_stress.c` e `scripts/stress.c`: componentes em C relacionados ao consumo de memória e à criação de processos.
- `Executaveis/`: pasta de executáveis do projeto.
- `requirements.txt`: dependências Python do projeto.
- `gerar_exe.txt`: instruções de geração de executável.

## Como o programa reúne os componentes

O script principal configura a inicialização do Windows por meio do componente de expansão, executa suas etapas de compactação e descompactação, monitora o estado `zerou_hd` para iniciar o script de janelas e tenta abrir o executável de estresse de memória. Portanto, o TelaAzul funciona como um ponto de entrada que reúne os três projetos em um só programa; os componentes continuam separados em seus próprios arquivos.

## Expansão de arquivo

`scripts/compress_decompress.py` representa uma sequência repetida por um caractere e uma quantidade, depois grava o caractere em blocos de 1 MiB no arquivo `repeated_text.txt`. A configuração atual usa `TAMANHO_FINAL_YTB = 1` e calcula o total como `1024 ** 8` bytes, um volume impraticável para armazenamento comum.

O script tenta marcar o arquivo como oculto no Windows e cria um atalho na pasta de inicialização do usuário. Se uma escrita falhar, ele marca `zerou_hd` e pode continuar tentando indefinidamente. Importar o módulo, por si só, não executa o bloco principal; executá-lo diretamente aciona a configuração de inicialização e a expansão.

## Experimento de memória

`scripts/ram_stress.c` e `scripts/stress.c` alocam e inicializam memória em blocos de 16 MiB, sem um limite de execução. Ambos tentam iniciar `stress.exe` na pasta do próprio executável. Como o programa secundário também inicia outro `stress.exe`, o número de processos pode crescer, além do consumo de memória. A falha de uma alocação não encerra o loop.

## Loop de janelas

`scripts/tab_open.py` executa um loop infinito que solicita ao Windows uma nova janela do Microsoft Edge. O comportamento pode abrir muitas janelas e consumir recursos rapidamente.

## Requisitos

- Windows, porque o programa usa `win32com`, arquivos ocultos, a pasta de inicialização e executáveis nativos.
- Python 3 para executar a versão em scripts.
- Pacotes Python `pywin32` e `PyInstaller` para executar ou gerar o arquivo `.exe`.
- GCC compatível com Windows para compilar os executáveis C.
- Microsoft Edge, usado pelo componente de abertura de janelas.

Ao executar pelos scripts, instale os pacotes necessários antes da primeira execução:

```powershell
python -m pip install -r requirements.txt
```

O `requirements.txt` inclui `pywin32`, necessário ao `win32com`, e `PyInstaller`, necessário para gerar o executável. Os demais módulos Python usados pelo projeto pertencem à biblioteca padrão do Python.

## Como iniciar o projeto

Use somente o ponto de entrada principal:

- Versão compilada: execute `Executaveis/tela_azul.exe`.
- Versão em scripts: execute `scripts/tela_azul.py`, por exemplo:

```powershell
python .\scripts\tela_azul.py
```

Não execute `compress_decompress.py`, `tab_open.py`, `ram_stress.exe` ou `stress.exe` como ponto de entrada do projeto. Esses arquivos são componentes internos chamados pelo programa principal. Executar cada componente separadamente também não reproduz a sequência de inicialização completa e pode iniciar imediatamente seu comportamento agressivo.

Em particular, não use os componentes diretamente sem entender o resultado. O caminho correto mantém o controle no `tela_azul.exe` ou no `tela_azul.py`.

## Como os executáveis são usados

Quando o projeto é compilado pelo `PyInstaller`, `stress.exe` e `ram_stress.exe` são incorporados ao pacote. O `tela_azul.exe` localiza os componentes extraídos em sua pasta temporária interna e inicia `ram_stress.exe` depois de `zerou_hd` ser ativado.

O `ram_stress.exe` inicia `stress.exe` na mesma pasta e depois passa a alocar memória em blocos de 16 MiB. Portanto, o executável principal tenta lançar dez instâncias de `ram_stress.exe`, e cada instância pode iniciar uma instância adicional de `stress.exe`.

Ao executar pelos scripts, os executáveis C precisam estar disponíveis em `Executaveis/` e, preferencialmente, ter sido compilados pela versão do arquivo `gerar_exe.txt`.

## Geração do executável

A sequência completa está em `gerar_exe.txt`. Ela compila `stress.c`, compila `ram_stress.c`, gera o pacote único do Python e move o resultado para `Executaveis/tela_azul.exe`.

Execute o conteúdo no PowerShell a partir da pasta raiz do projeto. Use GCC e Python já disponíveis no `PATH`:

```powershell
& .\gerar_exe.txt
```

Caso o arquivo seja executado pelo PowerShell com essa sintaxe, ele deve estar salvo em formato de script ou o conteúdo precisa ser copiado para o terminal. Para compilar manualmente, use os comandos definidos dentro de `gerar_exe.txt`.

## Sequência de execução do programa principal

1. Tenta criar um atalho `tela_azul.lnk` na pasta de inicialização do Windows.
2. `compactar()` cria apenas uma representação dos dados em memória; ela não possui os bytes completos.
3. Quatro operações de escrita começam em paralelo: uma no arquivo `repeated_text.txt` e três em `repeated_text1.txt`, `repeated_text2.txt` e `repeated_text3.txt`.
4. Cada operação tenta preencher arquivos até o tamanho configurado, em blocos de 1 MiB.
5. Quando uma escrita recebe um erro de espaço em disco, o módulo define `zerou_hd = True`.
6. O monitor inicia dez processos `ram_stress.exe` e, logo depois, chama o loop de abertura do Edge.
7. Os loops continuam até serem interrompidos manualmente ou até o sistema operacional fechar os processos por falta de recursos.

## Inicialização automática

Na primeira execução que consegue usar `win32com`, o programa tenta criar um atalho na pasta de Inicializar do usuário. Isso faz com que `tela_azul.exe` ou `tela_azul.py` seja acionado em sessões futuras, conforme o caminho usado na criação do atalho.

Para retirar esse comportamento, remova o atalho `tela_azul.lnk` da pasta de inicialização do Windows. Em execução pelos scripts, remova o atalho criado pela instalação anterior antes de executar novamente; o programa não remove o atalho por si só.

## Observações

- Os três componentes vieram de outros projetos meus no GitHub e foram reunidos neste repositório pelo TelaAzul.
- `gerar_exe.txt` contém instruções de compilação; elas não tornam esses programas seguros.
- Para estudar esses temas com segurança, prefira exemplos limitados, sem inicialização automática, sem loops de criação de processos e sem escrita ou alocação ilimitadas.
