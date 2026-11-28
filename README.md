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

## Observações

- Os três componentes vieram de outros projetos meus no GitHub e foram reunidos neste repositório pelo TelaAzul.
- `gerar_exe.txt` contém instruções de compilação; elas não tornam esses programas seguros.
- Para estudar esses temas com segurança, prefira exemplos limitados, sem inicialização automática, sem loops de criação de processos e sem escrita ou alocação ilimitadas.
