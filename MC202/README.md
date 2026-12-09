# MC202 — Estruturas de Dados

Disciplina de estruturas de dados, feita em **C**, com foco em alocação dinâmica de memória e implementação das estruturas do zero.

## Tarefas

| Arquivo | Destaques |
|---|---|
| `01_garcom.c` a `04_goat.c` | Primeiros programas em C: vetores, strings e ponteiros |
| `05_contatos.c` | Structs |
| `06_csr.c` | Matriz esparsa (formato CSR) com alocação dinâmica |
| `07_desordenacao.c` | Alocação dinâmica de structs |
| `08_conjuntos.c` | Listas ligadas: união, interseção e diferença de conjuntos |
| `09_vetor/` | Deque com vetor dinâmico, como TAD separado em `.h` e `.c` |
| `10_cartesiana.c` | Árvore cartesiana e percurso com fila |
| `11_autocomplete.c` | Autocompletar palavras |
| `12_indexador.c` | Indexador de textos |
| `13_indice.c` | Índice com árvore de busca |
| `14_hashing.c` | Tabela de espalhamento (hashing) |
| `15_difusao.c` | Grafos e busca em largura |

## Compilando

```bash
gcc -Wall -std=c99 -o programa 07_desordenacao.c
./programa < in.txt
```
