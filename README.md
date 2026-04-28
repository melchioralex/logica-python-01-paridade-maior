# Exercício de Lógica de Programação - Comparação e Operações em Python

Este repositório contém uma solução para um exercício prático de lógica de programação e algoritmos, focado em estruturas condicionais e operações aritméticas simples.

## 📝 O Problema

O objetivo do algoritmo é receber dois números inteiros positivos do usuário e realizar o seguinte processamento:

1. Identificar qual é o **maior** número entre os dois.
2. Verificar se o maior número é **par** ou **ímpar**.
3. Aplicar a regra de negócio:
   - **Se o maior for par:** Calcular `maior * menor`.
   - **Se o maior for ímpar:** Calcular `maior + menor`.
4. Exibir o resultado final.



## 🛠️ Lógica Aplicada (Pseudocódigo)

Abaixo está a representação da lógica utilizada:

INÍCIO

    // Entrada de dados inicial
    ESCREVA "Digite um número: "
    LEIA x
    ESCREVA "Digite mais um número: "
    LEIA y

    // Validação para garantir números positivos
    ENQUANTO (x < 0) OU (y < 0) FAÇA
        ESCREVA "Erro: Digite apenas números inteiros positivos."
        ESCREVA "Digite um número: "
        LEIA x
        ESCREVA "Digite mais um número: "
        LEIA y
    FIM_ENQUANTO

    // Definição de quem é o maior e o menor
    SE x > y ENTÃO
        maior <- x
        menor <- y
    SENÃO
        maior <- y
        menor <- x
    FIM_SE

    // Verificação de paridade e cálculo
    SE (maior MOD 2 = 0) ENTÃO
        resultado <- maior * menor
    SENÃO
        resultado <- maior + menor
    FIM_SE

    // Saída final
    ESCREVA "O resultado é: ", resultado

FIM