# 🐍 Exercícios de Python — Faculdade

> Coleção de **187 exercícios** resolvidos ao longo da graduação, organizados por nível de complexidade e tema. Do básico ao avançado — variáveis, estruturas de dados, POO, recursão, numpy e muito mais.

<br>

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Exercícios](https://img.shields.io/badge/Exercícios-187-success?style=for-the-badge)](./exercicios-python/)
[![Nível](https://img.shields.io/badge/Nível-Básico_ao_Avançado-orange?style=for-the-badge)]()
[![Status](https://img.shields.io/badge/Status-Completo-brightgreen?style=for-the-badge)]()

---

## 📌 Sobre este repositório

Este repositório reúne todos os exercícios práticos de Python desenvolvidos durante a faculdade. Cada arquivo foi **renomeado e categorizado** para facilitar a leitura e navegação, cobrindo desde conceitos fundamentais até tópicos como Programação Orientada a Objetos, recursão e bibliotecas científicas.

Ideal para revisar fundamentos, consultar implementações de referência ou acompanhar a progressão de aprendizado.

---

## 🗂️ Estrutura

```
exercicios-python/
├── 01-basico/
│   ├── 02-tipos-de-dados/       →  ex001 – ex006
│   ├── 03-condicionais/         →  ex007 – ex015
│   ├── 04-lacos/                →  ex016 – ex051
│   └── 05-strings/              →  ex052 – ex058
│
├── 02-intermediario/
│   ├── 01-funcoes/              →  ex059 – ex084
│   ├── 02-listas-e-dicionarios/ →  ex085 – ex116
│   ├── 03-tuplas-e-sets/        →  ex117 – ex119
│   └── 05-excecoes/             →  ex120 – ex122
│
└── 03-avancado/
    ├── 01-poo/                  →  ex123 – ex142
    ├── 02-heranca-e-polimorfismo/ → ex143 – ex151
    ├── 03-recursao/             →  ex152 – ex161
    ├── 04-modulos-e-pacotes/    →  ex162 – ex170
    └── 05-algoritmos/           →  ex171 – ex187
```

---

## 🚀 Como executar

Pré-requisito: Python 3.x instalado. Sem dependências externas na maioria dos exercícios.

```bash
# Clone o repositório
git clone https://github.com/seu-usuario/exercicios-python.git
cd exercicios-python

# Execute qualquer exercício diretamente
python 01-basico/03-condicionais/ex010_salary_adjustment.py

# Exemplos com bibliotecas (requer instalação)
pip install numpy pandas
python 03-avancado/04-modulos-e-pacotes/ex165_numpy_matrix_row_column_sum.py
```

---

## 📚 Tópicos cobertos

| Área | Tópicos | Exercícios |
|---|---|:---:|
| **Básico** | Tipos de dados, operadores, condicionais, laços, strings | 58 |
| **Intermediário** | Funções, lambdas, listas, dicionários, tuplas, exceções | 64 |
| **Avançado** | POO, herança, polimorfismo, recursão, numpy, algoritmos | 65 |

<details>
<summary><strong>Ver detalhamento completo por subtópico</strong></summary>

| Subtópico | Destaques |
|---|---|
| Condicionais | classificação de alunos, ajuste salarial, ordenação de valores |
| Laços | jogos round-robin, série de Fibonacci, contador com break/continue |
| Strings | verificador de palíndromo, contagem de dígitos, comparação reversa |
| Funções | `*args`, `**kwargs`, closures, funções de ordem superior, lambdas |
| Listas | estatísticas, remoção in-place, transposição de matriz, ordenação |
| Dicionários | registro de alunos, frequência de palavras, perfis aninhados |
| POO | encapsulamento, atributos privados/protegidos, contas bancárias |
| Herança | herança múltipla, polimorfismo, override de métodos |
| Recursão | fatorial, Fibonacci, soma de dígitos, potência, contagem regressiva |
| NumPy | `np.where`, broadcast, soma de matrizes, operações vetorizadas |
| Algoritmos | MDC (Euclides), verificador de primos, busca em matriz, quadrado mágico |

</details>

---

## 📋 Lista completa de exercícios

<details>
<summary><strong>01 · Básico — Tipos de dados e operadores (ex001–ex006)</strong></summary>

| # | Arquivo | Descrição |
|:---:|---|---|
| 1 | `ex001_boolean_and_comparison.py` | booleanos e operadores de comparação |
| 2 | `ex002_interactive_height_division.py` | divisão interativa com entrada do usuário |
| 3 | `ex003_equality_comparison.py` | comparação de igualdade entre valores |
| 4 | `ex004_three_digit_sum.py` | soma de três dígitos |
| 5 | `ex005_banknote_decomposition_100_50.py` | decomposição de notas de 100 e 50 |
| 6 | `ex006_three_digit_place_values.py` | valor posicional de algarismos |

</details>

<details>
<summary><strong>01 · Básico — Condicionais (ex007–ex015)</strong></summary>

| # | Arquivo | Descrição |
|:---:|---|---|
| 7 | `ex007_four_numbers_largest_incomplete_original.py` | maior entre 4 números (incompleto) |
| 8 | `ex008_four_numbers_largest_branching_original.py` | maior entre 4 números com ramificação |
| 9 | `ex009_three_values_largest_incomplete_original.py` | maior entre 3 valores |
| 10 | `ex010_salary_adjustment.py` | ajuste de salário por faixa |
| 11 | `ex011_student_grade_classification.py` | classificação de notas de alunos |
| 12 | `ex012_three_numbers_ordering.py` | ordenação de três números |
| 13 | `ex013_four_numbers_largest_smallest.py` | maior e menor entre 4 números |
| 14 | `ex014_positive_negative_zero.py` | classificação positivo / negativo / zero |
| 15 | `ex015_greater_of_two_numbers.py` | maior entre dois números |

</details>

<details>
<summary><strong>01 · Básico — Laços (ex016–ex051)</strong></summary>

| # | Arquivo | Descrição |
|:---:|---|---|
| 16 | `ex016_even_number_generator_repeat.py` | gerador de pares com repeat |
| 17 | `ex017_while_counter_one_to_five.py` | contador while de 1 a 5 |
| 18 | `ex018_supermarket_sum_until_zero.py` | soma de mercado até digitar zero |
| 19 | `ex019_long_counter_with_break.py` | contador com break |
| 20 | `ex020_while_continue_skip_numbers.py` | while com continue pulando números |
| 21 | `ex021_print_odd_numbers_with_continue.py` | impressão de ímpares com continue |
| 22 | `ex022_even_numbers_until_input.py` | pares até valor de entrada |
| 23 | `ex023_even_numbers_to_twenty.py` | pares até 20 |
| 24 | `ex024_sum_zero_to_one_hundred_trace.py` | soma de 0 a 100 com trace |
| 25 | `ex025_range_three_to_fourteen.py` | range de 3 a 14 |
| 26 | `ex026_descending_range_seven_to_minus_eight.py` | range decrescente de 7 a -8 |
| 27 | `ex027_round_robin_games_by_names.py` | jogos round-robin por nomes |
| 28 | `ex028_round_robin_games_by_index.py` | jogos round-robin por índice |
| 29 | `ex029_all_team_matchups.py` | todos os confrontos entre times |
| 30 | `ex030_number_divisors.py` | divisores de um número |
| 31 | `ex031_float_type_expression.py` | expressão com tipo float |
| 32 | `ex032_nested_divisor_counter.py` | contagem de divisores aninhada |
| 33 | `ex033_monthly_investment_interest.py` | juros de investimento mensal |
| 34 | `ex034_count_one_to_ten.py` | contador de 1 a 10 |
| 35 | `ex035_even_numbers_for_activity.py` | pares com for (atividade) |
| 36 | `ex036_sum_until_n_activity.py` | soma até N (atividade) |
| 37 | `ex037_multiplication_table_activity.py` | tabuada (atividade) |
| 38 | `ex038_descending_from_ten_to_input.py` | contagem regressiva de 10 ao input |
| 39 | `ex039_factorial_lpoo_activity.py` | fatorial iterativo (atividade LPOO) |
| 40 | `ex040_sum_multiples_of_three.py` | soma dos múltiplos de 3 |
| 41 | `ex041_count_negative_numbers_until_zero.py` | conta negativos até zero |
| 42 | `ex042_controlled_counter_until_input.py` | contador controlado até input |
| 43 | `ex043_average_until_zero.py` | média até digitar zero |
| 44 | `ex044_sum_until_over_hundred.py` | soma até ultrapassar 100 |
| 45 | `ex045_range_between_two_inputs.py` | range entre dois inputs |
| 46 | `ex046_three_digit_password_login.py` | login com senha de 3 dígitos |
| 47 | `ex047_fibonacci_lpoo_original.py` | Fibonacci iterativo (LPOO) |
| 48 | `ex048_descending_stars.py` | triângulo de estrelas decrescente |
| 49 | `ex049_custom_team_matchups.py` | confrontos de times customizados |
| 50 | `ex050_clock_counter_original.py` | contador tipo relógio |
| 51 | `ex051_guessing_game_random_number.py` | jogo de adivinhar número aleatório |

</details>

<details>
<summary><strong>01 · Básico — Strings (ex052–ex058)</strong></summary>

| # | Arquivo | Descrição |
|:---:|---|---|
| 52 | `ex052_interactive_reverse_word_compare.py` | comparação de palavra invertida |
| 53 | `ex053_digit_count_string.py` | contagem de dígitos em string |
| 54 | `ex054_print_letters_until_stop_word.py` | imprime letras até palavra de parada |
| 55 | `ex055_print_letters_until_pare.py` | imprime letras até "pare" |
| 56 | `ex056_palindrome_checker_lpoo.py` | verificador de palíndromo |
| 57 | `ex057_digit_sum_once.py` | soma de dígitos uma vez |
| 58 | `ex058_digit_sum_until_stop.py` | soma de dígitos até parar |

</details>

<details>
<summary><strong>02 · Intermediário — Funções (ex059–ex084)</strong></summary>

| # | Arquivo | Descrição |
|:---:|---|---|
| 59 | `ex059_average_with_varargs_builtin_sum.py` | média com *args e sum() nativo |
| 60 | `ex060_count_varargs.py` | contagem de argumentos variáveis |
| 61 | `ex061_average_with_varargs_manual_sum.py` | média com *args e soma manual |
| 62 | `ex062_library_kwargs_printer.py` | impressão de biblioteca com **kwargs |
| 63 | `ex063_even_number_generator_definition.py` | gerador de pares como função |
| 64 | `ex064_even_number_printer.py` | impressão de números pares |
| 65 | `ex065_names_starting_with_m_kwargs.py` | nomes com 'M' usando kwargs |
| 66 | `ex066_market_unique_items_printer.py` | itens únicos de mercado |
| 67 | `ex067_anonymous_functions_note.py` | nota sobre funções anônimas |
| 68 | `ex068_lambda_square_example.py` | lambda para quadrado de número |
| 69 | `ex069_map_double_numbers.py` | dobro de números com map |
| 70 | `ex070_filter_truthy_numbers.py` | filtro de valores truthy |
| 71 | `ex071_map_double_numbers_repeat.py` | map com dobro (repetição) |
| 72 | `ex072_sorted_doubled_numbers.py` | ordenação de números dobrados |
| 73 | `ex073_reverse_sorted_doubled_numbers.py` | ordenação reversa de dobros |
| 74 | `ex074_descending_doubled_numbers.py` | dobros em ordem decrescente |
| 75 | `ex075_zip_list_sum_lambda.py` | soma com zip e lambda |
| 76 | `ex076_custom_greeting_closure.py` | saudação customizada com closure |
| 77 | `ex077_higher_order_apply_triplo.py` | função de ordem superior — triplo |
| 78 | `ex078_docstring_note.py` | exemplo de docstring |
| 79 | `ex079_sum_docstring_example.py` | soma com docstring |
| 80 | `ex080_greeting_function_defaults.py` | saudação com parâmetros padrão |
| 81 | `ex081_args_concept_note.py` | conceito de *args |
| 82 | `ex082_sum_all_args.py` | soma de todos os args |
| 83 | `ex083_kwargs_concept_note.py` | conceito de **kwargs |
| 84 | `ex084_print_all_kwargs.py` | impressão de todos os kwargs |

</details>

<details>
<summary><strong>02 · Intermediário — Listas e Dicionários (ex085–ex116)</strong></summary>

| # | Arquivo | Descrição |
|:---:|---|---|
| 85 | `ex085_user_registry_dictionary.py` | cadastro de usuários em dicionário |
| 86 | `ex086_list_frequency_exercise.py` | frequência de elementos na lista |
| 87 | `ex087_list_statistics_report.py` | relatório estatístico de lista |
| 88 | `ex088_market_unique_items_list.py` | itens únicos de mercado em lista |
| 89 | `ex089_school_subject_grades_registry.py` | registro de notas por matéria |
| 90 | `ex090_student_profile_dictionary.py` | perfil de aluno em dicionário |
| 91 | `ex091_nested_character_dictionary.py` | dicionário de personagens aninhado |
| 92 | `ex092_student_records_iteration.py` | iteração em registros de alunos |
| 93 | `ex093_build_list_from_inputs.py` | construção de lista a partir de inputs |
| 94 | `ex094_sum_list_elements.py` | soma dos elementos da lista |
| 95 | `ex095_max_value_in_list.py` | maior valor na lista |
| 96 | `ex096_count_even_values_in_list.py` | contagem de pares na lista |
| 97 | `ex097_nested_list_positions.py` | posições em lista aninhada |
| 98 | `ex098_matrix_sum.py` | soma de matriz |
| 99 | `ex099_reverse_list_manual.py` | inversão manual de lista |
| 100 | `ex100_reverse_list_method.py` | inversão de lista com método |
| 101 | `ex101_remove_negative_values.py` | remoção de valores negativos |
| 102 | `ex102_remove_negative_values_in_place.py` | remoção in-place de negativos |
| 103 | `ex103_count_element_occurrences_lpoo.py` | contagem de ocorrências (LPOO) |
| 104 | `ex104_transpose_matrix.py` | transposição de matriz |
| 105 | `ex105_check_sorted_list_original.py` | verificação de lista ordenada |
| 106 | `ex106_check_sorted_list_boolean.py` | verificação booleana de ordenação |
| 107 | `ex107_sum_two_positions_fixed_list.py` | soma de duas posições (lista fixa) |
| 108 | `ex108_sum_two_positions_dynamic_list.py` | soma de duas posições (dinâmica) |
| 109 | `ex109_swap_first_and_last_values.py` | troca do primeiro e último valor |
| 110 | `ex110_search_value_in_list.py` | busca de valor em lista |
| 111 | `ex111_repeated_numbers_detector.py` | detector de números repetidos |
| 112 | `ex112_matrix_max_position.py` | posição do máximo em matriz |
| 113 | `ex113_matrix_row_max_values.py` | máximos por linha da matriz |
| 114 | `ex114_sort_list_in_place.py` | ordenação in-place de lista |
| 115 | `ex115_matrix_row_maximums.py` | máximos das linhas da matriz |
| 116 | `ex116_sum_two_matrices.py` | soma de duas matrizes |

</details>

<details>
<summary><strong>02 · Intermediário — Tuplas e Exceções (ex117–ex122)</strong></summary>

| # | Arquivo | Descrição |
|:---:|---|---|
| 117 | `ex117_tuple_max_value.py` | maior valor em tupla |
| 118 | `ex118_tuple_user_data.py` | dados de usuário em tupla |
| 119 | `ex119_tuple_reverse_manual.py` | inversão manual de tupla |
| 120 | `ex120_interactive_password_validator.py` | validador de senha interativo |
| 121 | `ex121_interactive_eval_calculator.py` | calculadora com eval |
| 122 | `ex122_try_except_number_input_lpoo.py` | try/except em entrada numérica |

</details>

<details>
<summary><strong>03 · Avançado — POO (ex123–ex142)</strong></summary>

| # | Arquivo | Descrição |
|:---:|---|---|
| 123 | `ex123_shopping_cart_products.py` | carrinho de compras com objetos |
| 124 | `ex124_simple_account_get_balance.py` | conta simples com get_balance |
| 125 | `ex125_account_class_counter.py` | classe conta com contador |
| 126 | `ex126_account_class_user_list.py` | contas em lista de usuários |
| 127 | `ex127_account_class_user_dictionary.py` | contas em dicionário |
| 128 | `ex128_bank_accounts_with_withdraw_helper.py` | contas com helper de saque |
| 129 | `ex129_bank_accounts_with_super_withdraw.py` | contas com super().saque |
| 130 | `ex130_student_average_print_method.py` | média de aluno (método print) |
| 131 | `ex131_student_average_return_method.py` | média de aluno (método return) |
| 132 | `ex132_rectangle_area_perimeter.py` | área e perímetro de retângulo |
| 133 | `ex133_account_balance_deposit_withdraw.py` | saldo, depósito e saque |
| 134 | `ex134_poo_abstraction_note_with_invalid_identifier.py` | nota sobre abstração POO |
| 135 | `ex135_person_basic_attributes.py` | atributos básicos de pessoa |
| 136 | `ex136_person_speak_method.py` | método falar em pessoa |
| 137 | `ex137_person_protected_age.py` | atributo de idade protegido |
| 138 | `ex138_bank_account_private_balance.py` | saldo privado em conta bancária |
| 139 | `ex139_bank_account_name_mangling_error_demo.py` | demonstração de name mangling |
| 140 | `ex140_product_encapsulation_price.py` | encapsulamento de preço de produto |
| 141 | `ex141_formatted_key_example.py` | exemplo de chave formatada |
| 142 | `ex142_car_state_encapsulation.py` | encapsulamento de estado do carro |

</details>

<details>
<summary><strong>03 · Avançado — Herança e Polimorfismo (ex143–ex151)</strong></summary>

| # | Arquivo | Descrição |
|:---:|---|---|
| 143 | `ex143_payment_method_polymorphism.py` | polimorfismo em métodos de pagamento |
| 144 | `ex144_employee_bonus_inheritance.py` | herança com bônus de funcionário |
| 145 | `ex145_animal_dog_inheritance.py` | herança animal → cachorro |
| 146 | `ex146_employee_manager_inheritance.py` | herança funcionário → gerente |
| 147 | `ex147_multiple_inheritance_methods.py` | herança múltipla com métodos |
| 148 | `ex148_private_attribute_inheritance_demo.py` | atributo privado em herança |
| 149 | `ex149_animal_polymorphism_emit_sound.py` | polimorfismo com emitir som |
| 150 | `ex150_shape_polymorphism_lpoo.py` | polimorfismo de formas (LPOO) |
| 151 | `ex151_shape_polymorphism_lpoo_repeat.py` | polimorfismo de formas (repetição) |

</details>

<details>
<summary><strong>03 · Avançado — Recursão (ex152–ex161)</strong></summary>

| # | Arquivo | Descrição |
|:---:|---|---|
| 152 | `ex152_recursive_factorial_descending.py` | fatorial recursivo decrescente |
| 153 | `ex153_recursive_counter_to_five.py` | contador recursivo até 5 |
| 154 | `ex154_interactive_recursive_counter_limit.py` | contador recursivo com limite |
| 155 | `ex155_recursive_natural_sum.py` | soma natural recursiva |
| 156 | `ex156_recursive_count_sum.py` | contagem e soma recursiva |
| 157 | `ex157_recursive_sum_to_n.py` | soma recursiva até N |
| 158 | `ex158_recursive_fibonacci.py` | Fibonacci recursivo |
| 159 | `ex159_recursive_power.py` | potência recursiva |
| 160 | `ex160_recursive_countdown_printer.py` | impressão recursiva regressiva |
| 161 | `ex161_recursive_digit_sum.py` | soma de dígitos recursiva |

</details>

<details>
<summary><strong>03 · Avançado — NumPy e Algoritmos (ex162–ex187)</strong></summary>

| # | Arquivo | Descrição |
|:---:|---|---|
| 162 | `ex162_pandas_import_example.py` | exemplo de importação do pandas |
| 163 | `ex163_numpy_where_manual_zip.py` | numpy.where com zip manual |
| 164 | `ex164_numpy_where_vectorized.py` | numpy.where vetorizado |
| 165 | `ex165_numpy_matrix_row_column_sum.py` | soma de linhas e colunas com numpy |
| 166 | `ex166_numpy_matrix_row_broadcast.py` | broadcast de linhas com numpy |
| 167 | `ex167_numpy_array_inplace_double.py` | dobro in-place em array numpy |
| 168 | `ex168_numpy_where_positive_to_two_negative_to_minus_two.py` | where positivo→2, negativo→-2 |
| 169 | `ex169_numpy_where_positive_to_two_else_original.py` | where positivo→2, senão original |
| 170 | `ex170_numpy_array_sum_vector.py` | soma de vetor numpy |
| 171 | `ex171_euclidean_mdc_trace.py` | MDC euclidiano com trace |
| 172 | `ex172_interactive_prime_checker.py` | verificador de número primo |
| 173 | `ex173_empty_prime_function_example.py` | função primo (template) |
| 174 | `ex174_interactive_prime_checker_repeat.py` | verificador de primo (repetição) |
| 175 | `ex175_word_frequency_fixed_list.py` | frequência de palavras (lista fixa) |
| 176 | `ex176_word_frequency_parameterized.py` | frequência de palavras parametrizada |
| 177 | `ex177_prime_filter_exercise.py` | filtro de primos (exercício) |
| 178 | `ex178_prime_filter_constant_output_exercise.py` | filtro de primos (saída constante) |
| 179 | `ex179_filter_values_greater_than_two.py` | filtro de valores maiores que 2 |
| 180 | `ex180_iterative_fibonacci_ten.py` | Fibonacci iterativo (10 termos) |
| 181 | `ex181_iterative_fibonacci_five.py` | Fibonacci iterativo (5 termos) |
| 182 | `ex182_matrix_sum_pure_python.py` | soma de matrizes em Python puro |
| 183 | `ex183_matrix_value_search_lpoo_original.py` | busca de valor em matriz (LPOO) |
| 184 | `ex184_interactive_matrix_builder.py` | construtor interativo de matriz |
| 185 | `ex185_magic_square_check.py` | verificação de quadrado mágico |
| 186 | `ex186_replace_even_matrix_values_with_zero.py` | substitui pares da matriz por zero |
| 187 | `ex187_multiply_two_matrices_elementwise.py` | multiplicação elemento a elemento |

</details>

---

## 🧭 Origem

Os arquivos foram extraídos e organizados a partir de dois notebooks Jupyter da faculdade:

- `refatorado_codigos_salovos` — 98 exercícios
- `refatorado_untitled_2` — 104 exercícios (15 descartados por serem auxiliares)

As pastas originais foram preservadas. Os arquivos foram **copiados**, renomeados com padrão `ex{NNN}_descricao.py` e distribuídos na nova estrutura.

---

<div align="center">

Feito com dedicação durante a graduação 🎓

</div>
