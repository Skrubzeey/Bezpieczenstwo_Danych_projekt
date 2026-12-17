# Tabele wyników (wygenerowane przez experiments/analyze.py)

## Maszyna: edvard

### Czas w funkcji n (m = 16)

| zbiór | n | m | algorytm | mediana [ms] | IQR [ms] | powtórzenia | porównania | porównania / n | wystąpienia |
|---|---|---|---|---|---|---|---|---|---|
| wzorzec wszędzie | 1000 | 16 | KMP | 0.202 | 0.0026 | 10 | 1000 | 1 | 985 |
| wzorzec wszędzie | 1000 | 16 | naiwny | 1.28 | 0.0776 | 10 | 15760 | 15.8 | 985 |
| wzorzec wszędzie | 10000 | 16 | KMP | 1.74 | 0.00635 | 10 | 10000 | 1 | 9985 |
| wzorzec wszędzie | 10000 | 16 | naiwny | 12 | 1.11 | 10 | 159760 | 16 | 9985 |
| wzorzec wszędzie | 100000 | 16 | KMP | 16.9 | 1.45 | 10 | 100000 | 1 | 99985 |
| wzorzec wszędzie | 100000 | 16 | naiwny | 128 | 12.6 | 10 | 1599760 | 16 | 99985 |
| wzorzec wszędzie | 1000000 | 16 | KMP | 195 | 14 | 10 | 1000000 | 1 | 999985 |
| wzorzec wszędzie | 1000000 | 16 | naiwny | 1.34e+03 | 45.1 | 10 | 15999760 | 16 | 999985 |
| pesymistyczny KMP | 1000 | 16 | KMP | 0.227 | 0.0333 | 10 | 1930 | 1.93 | 0 |
| pesymistyczny KMP | 1000 | 16 | naiwny | 0.562 | 0.00525 | 10 | 8404 | 8.4 | 0 |
| pesymistyczny KMP | 10000 | 16 | KMP | 2.23 | 0.955 | 10 | 19375 | 1.94 | 0 |
| pesymistyczny KMP | 10000 | 16 | naiwny | 5.71 | 0.349 | 10 | 84880 | 8.49 | 0 |
| pesymistyczny KMP | 100000 | 16 | KMP | 23.9 | 5.56 | 10 | 193750 | 1.94 | 0 |
| pesymistyczny KMP | 100000 | 16 | naiwny | 68.3 | 11.9 | 10 | 849880 | 8.5 | 0 |
| pesymistyczny KMP | 1000000 | 16 | KMP | 234 | 7.31 | 10 | 1937500 | 1.94 | 0 |
| pesymistyczny KMP | 1000000 | 16 | naiwny | 650 | 63.1 | 10 | 8499880 | 8.5 | 0 |
| pesymistyczny naiwny | 1000 | 16 | KMP | 0.309 | 0.00267 | 10 | 1985 | 1.99 | 0 |
| pesymistyczny naiwny | 1000 | 16 | naiwny | 1.23 | 0.0228 | 10 | 15760 | 15.8 | 0 |
| pesymistyczny naiwny | 10000 | 16 | KMP | 3.07 | 0.178 | 10 | 19985 | 2 | 0 |
| pesymistyczny naiwny | 10000 | 16 | naiwny | 12.7 | 0.654 | 10 | 159760 | 16 | 0 |
| pesymistyczny naiwny | 100000 | 16 | KMP | 25.1 | 2.22 | 10 | 199985 | 2 | 0 |
| pesymistyczny naiwny | 100000 | 16 | naiwny | 119 | 14.2 | 10 | 1599760 | 16 | 0 |
| pesymistyczny naiwny | 1000000 | 16 | KMP | 267 | 14.9 | 10 | 1999985 | 2 | 0 |
| pesymistyczny naiwny | 1000000 | 16 | naiwny | 1.19e+03 | 67.8 | 10 | 15999760 | 16 | 0 |
| naturalny EN | 1000 | 16 | KMP | 0.0914 | 0.00105 | 10 | 1003 | 1 | 1 |
| naturalny EN | 1000 | 16 | naiwny | 0.117 | 0.000675 | 10 | 1004 | 1 | 1 |
| naturalny EN | 10000 | 16 | KMP | 1.01 | 0.014 | 10 | 10565 | 1.06 | 1 |
| naturalny EN | 10000 | 16 | naiwny | 1.32 | 0.456 | 10 | 10722 | 1.07 | 1 |
| naturalny EN | 100000 | 16 | KMP | 11.5 | 1.29 | 10 | 118694 | 1.19 | 1 |
| naturalny EN | 100000 | 16 | naiwny | 12.8 | 0.585 | 10 | 118793 | 1.19 | 1 |
| naturalny EN | 1000000 | 16 | KMP | 104 | 15.6 | 10 | 1070326 | 1.07 | 7 |
| naturalny EN | 1000000 | 16 | naiwny | 127 | 3.56 | 10 | 1098805 | 1.1 | 7 |
| naturalny PL | 1000 | 16 | KMP | 0.0955 | 0.00743 | 10 | 1040 | 1.04 | 1 |
| naturalny PL | 1000 | 16 | naiwny | 0.12 | 0.00415 | 10 | 1044 | 1.04 | 1 |
| naturalny PL | 10000 | 16 | KMP | 0.951 | 0.0255 | 10 | 10483 | 1.05 | 1 |
| naturalny PL | 10000 | 16 | naiwny | 1.53 | 0.12 | 10 | 10497 | 1.05 | 1 |
| naturalny PL | 100000 | 16 | KMP | 13.4 | 0.545 | 10 | 102411 | 1.02 | 1 |
| naturalny PL | 100000 | 16 | naiwny | 17.1 | 1.31 | 10 | 102840 | 1.03 | 1 |
| naturalny PL | 1000000 | 16 | KMP | 115 | 14.3 | 10 | 1031939 | 1.03 | 2 |
| naturalny PL | 1000000 | 16 | naiwny | 126 | 7.28 | 10 | 1033825 | 1.03 | 2 |
| losowy σ=2 | 1000 | 16 | KMP | 0.269 | 0.00205 | 10 | 1467 | 1.47 | 1 |
| losowy σ=2 | 1000 | 16 | naiwny | 0.228 | 0.0315 | 10 | 1985 | 1.99 | 1 |
| losowy σ=2 | 10000 | 16 | KMP | 1.67 | 0.0878 | 10 | 14001 | 1.4 | 1 |
| losowy σ=2 | 10000 | 16 | naiwny | 2.19 | 0.409 | 10 | 19694 | 1.97 | 1 |
| losowy σ=2 | 100000 | 16 | KMP | 18.3 | 1.39 | 10 | 135801 | 1.36 | 4 |
| losowy σ=2 | 100000 | 16 | naiwny | 20.8 | 3.46 | 10 | 199622 | 2 | 4 |
| losowy σ=2 | 1000000 | 16 | KMP | 202 | 12 | 10 | 1437774 | 1.44 | 18 |
| losowy σ=2 | 1000000 | 16 | naiwny | 210 | 7.73 | 10 | 2000096 | 2 | 18 |
| losowy σ=256 (bajty) | 1000 | 16 | KMP | 0.107 | 0.00177 | 10 | 1005 | 1 | 1 |
| losowy σ=256 (bajty) | 1000 | 16 | naiwny | 0.116 | 0.00085 | 10 | 1005 | 1 | 1 |
| losowy σ=256 (bajty) | 10000 | 16 | KMP | 0.953 | 0.181 | 10 | 10041 | 1 | 1 |
| losowy σ=256 (bajty) | 10000 | 16 | naiwny | 1.23 | 0.16 | 10 | 10041 | 1 | 1 |
| losowy σ=256 (bajty) | 100000 | 16 | KMP | 10.1 | 2.77 | 10 | 100435 | 1 | 1 |
| losowy σ=256 (bajty) | 100000 | 16 | naiwny | 13.8 | 1.45 | 10 | 100436 | 1 | 1 |
| losowy σ=256 (bajty) | 1000000 | 16 | KMP | 131 | 37.3 | 10 | 1003888 | 1 | 1 |
| losowy σ=256 (bajty) | 1000000 | 16 | naiwny | 140 | 24.3 | 10 | 1003896 | 1 | 1 |
| losowy σ=26 | 1000 | 16 | KMP | 0.109 | 0.000675 | 10 | 1032 | 1.03 | 1 |
| losowy σ=26 | 1000 | 16 | naiwny | 0.117 | 0.005 | 10 | 1037 | 1.04 | 1 |
| losowy σ=26 | 10000 | 16 | KMP | 1.29 | 0.0548 | 10 | 10375 | 1.04 | 1 |
| losowy σ=26 | 10000 | 16 | naiwny | 1.06 | 0.0748 | 10 | 10388 | 1.04 | 1 |
| losowy σ=26 | 100000 | 16 | KMP | 13 | 2.24 | 10 | 103812 | 1.04 | 1 |
| losowy σ=26 | 100000 | 16 | naiwny | 13.3 | 2.29 | 10 | 103970 | 1.04 | 1 |
| losowy σ=26 | 1000000 | 16 | KMP | 134 | 27.4 | 10 | 1038677 | 1.04 | 1 |
| losowy σ=26 | 1000000 | 16 | naiwny | 128 | 16.8 | 10 | 1040244 | 1.04 | 1 |
| losowy σ=26 | 10000000 | 16 | KMP | 1.12e+03 | 55.6 | 10 | 10385137 | 1.04 | 1 |
| losowy σ=26 | 10000000 | 16 | naiwny | 1.2e+03 | 47.8 | 10 | 10400439 | 1.04 | 1 |
| losowy σ=4 (DNA) | 1000 | 16 | KMP | 0.139 | 0.00185 | 10 | 1241 | 1.24 | 1 |
| losowy σ=4 (DNA) | 1000 | 16 | naiwny | 0.128 | 0.00973 | 10 | 1310 | 1.31 | 1 |
| losowy σ=4 (DNA) | 10000 | 16 | KMP | 1.59 | 0.368 | 10 | 12502 | 1.25 | 1 |
| losowy σ=4 (DNA) | 10000 | 16 | naiwny | 3.13 | 3.76 | 10 | 13294 | 1.33 | 1 |
| losowy σ=4 (DNA) | 100000 | 16 | KMP | 16.3 | 0.682 | 10 | 125037 | 1.25 | 1 |
| losowy σ=4 (DNA) | 100000 | 16 | naiwny | 14.5 | 2.4 | 10 | 133375 | 1.33 | 1 |
| losowy σ=4 (DNA) | 1000000 | 16 | KMP | 181 | 33.8 | 10 | 1249289 | 1.25 | 1 |
| losowy σ=4 (DNA) | 1000000 | 16 | naiwny | 170 | 20.1 | 10 | 1333010 | 1.33 | 1 |

### Czas i pamięć w funkcji m (n = 20 000)

| zbiór | n | m | algorytm | mediana [ms] | IQR [ms] | powtórzenia | porównania | pamięć szczytowa [B] |
|---|---|---|---|---|---|---|---|---|
| wzorzec wszędzie | 20000 | 4 | KMP | 3.18 | 0.19 | 10 | 20000 | 8.02e+05 |
| wzorzec wszędzie | 20000 | 4 | naiwny | 6.96 | 0.098 | 10 | 79988 | 8.02e+05 |
| wzorzec wszędzie | 20000 | 8 | KMP | 4.03 | 0.208 | 10 | 20000 | 8.01e+05 |
| wzorzec wszędzie | 20000 | 8 | naiwny | 15.2 | 0.541 | 10 | 159944 | 8.01e+05 |
| wzorzec wszędzie | 20000 | 16 | KMP | 3.99 | 0.159 | 10 | 20000 | 8.01e+05 |
| wzorzec wszędzie | 20000 | 16 | naiwny | 28.1 | 1.33 | 10 | 319760 | 8.01e+05 |
| wzorzec wszędzie | 20000 | 32 | KMP | 3.21 | 0.192 | 10 | 20000 | 8.01e+05 |
| wzorzec wszędzie | 20000 | 32 | naiwny | 45.9 | 4.42 | 10 | 639008 | 8.01e+05 |
| wzorzec wszędzie | 20000 | 64 | KMP | 3.36 | 0.394 | 10 | 20000 | 8e+05 |
| wzorzec wszędzie | 20000 | 64 | naiwny | 85.4 | 4.98 | 10 | 1275968 | 8e+05 |
| wzorzec wszędzie | 20000 | 128 | KMP | 3.58 | 0.909 | 10 | 20000 | 7.99e+05 |
| wzorzec wszędzie | 20000 | 128 | naiwny | 206 | 39.2 | 10 | 2543744 | 7.98e+05 |
| wzorzec wszędzie | 20000 | 256 | KMP | 6.5 | 3.72 | 10 | 20000 | 7.95e+05 |
| wzorzec wszędzie | 20000 | 256 | naiwny | 391 | 19.8 | 10 | 5054720 | 7.93e+05 |
| wzorzec wszędzie | 20000 | 512 | KMP | 4.43 | 1.11 | 10 | 20000 | 7.98e+05 |
| wzorzec wszędzie | 20000 | 512 | naiwny | 876 | 84 | 10 | 9978368 | 7.85e+05 |
| wzorzec wszędzie | 20000 | 1024 | KMP | 3.95 | 0.549 | 10 | 20000 | 7.82e+05 |
| wzorzec wszędzie | 20000 | 1024 | naiwny | 1.85e+03 | 146 | 10 | 19432448 | 7.5e+05 |
| pesymistyczny KMP | 20000 | 4 | KMP | 5.26 | 0.269 | 10 | 35000 | 40 |
| pesymistyczny KMP | 20000 | 4 | naiwny | 5.32 | 0.199 | 10 | 49994 | 0 |
| pesymistyczny KMP | 20000 | 8 | KMP | 5.47 | 0.143 | 10 | 37500 | 72 |
| pesymistyczny KMP | 20000 | 8 | naiwny | 8.92 | 1.04 | 10 | 89972 | 0 |
| pesymistyczny KMP | 20000 | 16 | KMP | 5.47 | 0.221 | 10 | 38750 | 136 |
| pesymistyczny KMP | 20000 | 16 | naiwny | 11.3 | 0.415 | 10 | 169880 | 0 |
| pesymistyczny KMP | 20000 | 32 | KMP | 5.3 | 0.942 | 10 | 39375 | 264 |
| pesymistyczny KMP | 20000 | 32 | naiwny | 21.7 | 2.89 | 10 | 329504 | 0 |
| pesymistyczny KMP | 20000 | 64 | KMP | 4.47 | 0.0572 | 10 | 39656 | 520 |
| pesymistyczny KMP | 20000 | 64 | naiwny | 44.4 | 5.01 | 10 | 648464 | 0 |
| pesymistyczny KMP | 20000 | 128 | KMP | 5.65 | 0.292 | 10 | 39812 | 1.03e+03 |
| pesymistyczny KMP | 20000 | 128 | naiwny | 82.8 | 3.54 | 10 | 1283376 | 0 |
| pesymistyczny KMP | 20000 | 256 | KMP | 5.72 | 0.191 | 10 | 39890 | 2.06e+03 |
| pesymistyczny KMP | 20000 | 256 | naiwny | 178 | 38 | 10 | 2540912 | 0 |
| pesymistyczny KMP | 20000 | 512 | KMP | 5.26 | 0.383 | 10 | 39929 | 9.18e+03 |
| pesymistyczny KMP | 20000 | 512 | naiwny | 396 | 90.3 | 10 | 5006832 | 0 |
| pesymistyczny KMP | 20000 | 1024 | KMP | 5.82 | 0.695 | 10 | 39437 | 2.97e+04 |
| pesymistyczny KMP | 20000 | 1024 | naiwny | 837 | 95 | 10 | 9856240 | 0 |
| pesymistyczny naiwny | 20000 | 4 | KMP | 5.17 | 0.142 | 10 | 39997 | 40 |
| pesymistyczny naiwny | 20000 | 4 | naiwny | 7.12 | 1.3 | 10 | 79988 | 0 |
| pesymistyczny naiwny | 20000 | 8 | KMP | 5.66 | 1.18 | 10 | 39993 | 72 |
| pesymistyczny naiwny | 20000 | 8 | naiwny | 13 | 2.8 | 10 | 159944 | 0 |
| pesymistyczny naiwny | 20000 | 16 | KMP | 5.95 | 1.05 | 10 | 39985 | 136 |
| pesymistyczny naiwny | 20000 | 16 | naiwny | 21 | 3.16 | 10 | 319760 | 0 |
| pesymistyczny naiwny | 20000 | 32 | KMP | 5.02 | 0.379 | 10 | 39969 | 264 |
| pesymistyczny naiwny | 20000 | 32 | naiwny | 44.5 | 6.39 | 10 | 639008 | 0 |
| pesymistyczny naiwny | 20000 | 64 | KMP | 6.43 | 0.669 | 10 | 39937 | 520 |
| pesymistyczny naiwny | 20000 | 64 | naiwny | 89.1 | 17.9 | 10 | 1275968 | 0 |
| pesymistyczny naiwny | 20000 | 128 | KMP | 6.2 | 0.139 | 10 | 39873 | 1.03e+03 |
| pesymistyczny naiwny | 20000 | 128 | naiwny | 184 | 22.2 | 10 | 2543744 | 0 |
| pesymistyczny naiwny | 20000 | 256 | KMP | 5.29 | 0.543 | 10 | 39745 | 2.06e+03 |
| pesymistyczny naiwny | 20000 | 256 | naiwny | 346 | 59.7 | 10 | 5054720 | 0 |
| pesymistyczny naiwny | 20000 | 512 | KMP | 5.62 | 0.294 | 10 | 39489 | 9.18e+03 |
| pesymistyczny naiwny | 20000 | 512 | naiwny | 884 | 81.6 | 10 | 9978368 | 0 |
| pesymistyczny naiwny | 20000 | 1024 | KMP | 5.55 | 0.944 | 10 | 38977 | 2.97e+04 |
| pesymistyczny naiwny | 20000 | 1024 | naiwny | 1.88e+03 | 111 | 10 | 19432448 | 0 |
| naturalny EN | 20000 | 4 | KMP | 1.75 | 0.48 | 10 | 20613 | 284 |
| naturalny EN | 20000 | 4 | naiwny | 2.22 | 0.0557 | 10 | 21046 | 252 |
| naturalny EN | 20000 | 8 | KMP | 2.14 | 0.0432 | 10 | 21869 | 156 |
| naturalny EN | 20000 | 8 | naiwny | 2.61 | 0.0148 | 10 | 22640 | 92 |
| naturalny EN | 20000 | 16 | KMP | 1.86 | 0.0628 | 10 | 20634 | 220 |
| naturalny EN | 20000 | 16 | naiwny | 2.76 | 0.138 | 10 | 20649 | 92 |
| naturalny EN | 20000 | 32 | KMP | 2.38 | 0.0178 | 10 | 20316 | 348 |
| naturalny EN | 20000 | 32 | naiwny | 2.89 | 0.0405 | 10 | 20643 | 92 |
| naturalny EN | 20000 | 64 | KMP | 2.6 | 0.0263 | 10 | 20425 | 632 |
| naturalny EN | 20000 | 64 | naiwny | 2.79 | 0.0823 | 10 | 20463 | 120 |
| naturalny EN | 20000 | 128 | KMP | 2.77 | 0.0151 | 10 | 21165 | 1.14e+03 |
| naturalny EN | 20000 | 128 | naiwny | 3.14 | 0.0751 | 10 | 21333 | 120 |
| naturalny EN | 20000 | 256 | KMP | 2.57 | 0.459 | 10 | 21844 | 2.14e+03 |
| naturalny EN | 20000 | 256 | naiwny | 2.91 | 0.134 | 10 | 21868 | 92 |
| naturalny EN | 20000 | 512 | KMP | 2.84 | 0.266 | 10 | 20997 | 4.22e+03 |
| naturalny EN | 20000 | 512 | naiwny | 2.96 | 0.258 | 10 | 21265 | 120 |
| naturalny EN | 20000 | 1024 | KMP | 2.94 | 0.217 | 10 | 20898 | 8.31e+03 |
| naturalny EN | 20000 | 1024 | naiwny | 2.71 | 0.0458 | 10 | 21180 | 120 |
| naturalny PL | 20000 | 4 | KMP | 2.16 | 0.43 | 10 | 20441 | 152 |
| naturalny PL | 20000 | 4 | naiwny | 2.33 | 0.121 | 10 | 20515 | 120 |
| naturalny PL | 20000 | 8 | KMP | 1.8 | 0.0472 | 10 | 20618 | 156 |
| naturalny PL | 20000 | 8 | naiwny | 2.35 | 0.0397 | 10 | 20630 | 92 |
| naturalny PL | 20000 | 16 | KMP | 2.58 | 0.0253 | 10 | 23108 | 280 |
| naturalny PL | 20000 | 16 | naiwny | 2.55 | 0.0654 | 10 | 23266 | 152 |
| naturalny PL | 20000 | 32 | KMP | 2.38 | 0.056 | 10 | 20216 | 376 |
| naturalny PL | 20000 | 32 | naiwny | 2.92 | 0.188 | 10 | 20238 | 120 |
| naturalny PL | 20000 | 64 | KMP | 2.9 | 0.0767 | 10 | 21365 | 632 |
| naturalny PL | 20000 | 64 | naiwny | 3.1 | 0.415 | 10 | 21449 | 120 |
| naturalny PL | 20000 | 128 | KMP | 3.22 | 0.298 | 10 | 20203 | 1.18e+03 |
| naturalny PL | 20000 | 128 | naiwny | 4.04 | 0.182 | 10 | 20258 | 152 |
| naturalny PL | 20000 | 256 | KMP | 2.75 | 0.498 | 10 | 20644 | 2.17e+03 |
| naturalny PL | 20000 | 256 | naiwny | 2.57 | 0.0894 | 10 | 20847 | 120 |
| naturalny PL | 20000 | 512 | KMP | 2.6 | 0.0429 | 10 | 20152 | 4.25e+03 |
| naturalny PL | 20000 | 512 | naiwny | 3.16 | 0.0292 | 10 | 20195 | 152 |
| naturalny PL | 20000 | 1024 | KMP | 2.34 | 0.042 | 10 | 20771 | 8.31e+03 |
| naturalny PL | 20000 | 1024 | naiwny | 2.65 | 0.623 | 10 | 20944 | 152 |
| losowy σ=2 | 20000 | 4 | KMP | 3.7 | 0.155 | 10 | 28776 | 4.54e+04 |
| losowy σ=2 | 20000 | 4 | naiwny | 3.99 | 0.462 | 10 | 37456 | 4.54e+04 |
| losowy σ=2 | 20000 | 8 | KMP | 3.32 | 0.989 | 10 | 27344 | 672 |
| losowy σ=2 | 20000 | 8 | naiwny | 3.72 | 0.898 | 10 | 40028 | 608 |
| losowy σ=2 | 20000 | 16 | KMP | 3.9 | 0.387 | 10 | 29976 | 160 |
| losowy σ=2 | 20000 | 16 | naiwny | 3.88 | 0.697 | 10 | 39946 | 32 |
| losowy σ=2 | 20000 | 32 | KMP | 3.29 | 0.311 | 10 | 27331 | 288 |
| losowy σ=2 | 20000 | 32 | naiwny | 4.01 | 1.09 | 10 | 39488 | 32 |
| losowy σ=2 | 20000 | 64 | KMP | 3.62 | 1.05 | 10 | 29208 | 544 |
| losowy σ=2 | 20000 | 64 | naiwny | 3.68 | 1.12 | 10 | 39767 | 32 |
| losowy σ=2 | 20000 | 128 | KMP | 3.45 | 1.27 | 10 | 26833 | 1.06e+03 |
| losowy σ=2 | 20000 | 128 | naiwny | 3.76 | 0.852 | 10 | 40002 | 32 |
| losowy σ=2 | 20000 | 256 | KMP | 3.52 | 0.347 | 10 | 28725 | 2.08e+03 |
| losowy σ=2 | 20000 | 256 | naiwny | 3.61 | 0.557 | 10 | 39990 | 32 |
| losowy σ=2 | 20000 | 512 | KMP | 3.9 | 1 | 10 | 27820 | 4.13e+03 |
| losowy σ=2 | 20000 | 512 | naiwny | 3.61 | 0.291 | 10 | 39862 | 32 |
| losowy σ=2 | 20000 | 1024 | KMP | 3.66 | 0.815 | 10 | 26714 | 8.22e+03 |
| losowy σ=2 | 20000 | 1024 | naiwny | 3.51 | 0.148 | 10 | 38918 | 32 |
| losowy σ=256 (bajty) | 20000 | 4 | KMP | 2.03 | 0.0567 | 10 | 20085 | 64 |
| losowy σ=256 (bajty) | 20000 | 4 | naiwny | 3.31 | 0.209 | 10 | 20085 | 32 |
| losowy σ=256 (bajty) | 20000 | 8 | KMP | 2.37 | 0.0232 | 10 | 20068 | 96 |
| losowy σ=256 (bajty) | 20000 | 8 | naiwny | 3.19 | 0.267 | 10 | 20068 | 32 |
| losowy σ=256 (bajty) | 20000 | 16 | KMP | 2.48 | 0.0238 | 10 | 20071 | 160 |
| losowy σ=256 (bajty) | 20000 | 16 | naiwny | 3.17 | 0.0399 | 10 | 20072 | 32 |
| losowy σ=256 (bajty) | 20000 | 32 | KMP | 2.44 | 0.0289 | 10 | 20056 | 288 |
| losowy σ=256 (bajty) | 20000 | 32 | naiwny | 3.01 | 0.0198 | 10 | 20057 | 32 |
| losowy σ=256 (bajty) | 20000 | 64 | KMP | 2.47 | 0.0319 | 10 | 20076 | 544 |
| losowy σ=256 (bajty) | 20000 | 64 | naiwny | 3.15 | 0.158 | 10 | 20075 | 32 |
| losowy σ=256 (bajty) | 20000 | 128 | KMP | 2.54 | 0.068 | 10 | 20082 | 1.06e+03 |
| losowy σ=256 (bajty) | 20000 | 128 | naiwny | 3.18 | 0.246 | 10 | 20082 | 32 |
| losowy σ=256 (bajty) | 20000 | 256 | KMP | 2.59 | 0.0761 | 10 | 20075 | 2.08e+03 |
| losowy σ=256 (bajty) | 20000 | 256 | naiwny | 3.05 | 0.0487 | 10 | 20074 | 32 |
| losowy σ=256 (bajty) | 20000 | 512 | KMP | 2.83 | 0.468 | 10 | 20073 | 4.13e+03 |
| losowy σ=256 (bajty) | 20000 | 512 | naiwny | 3.14 | 0.0428 | 10 | 20074 | 32 |
| losowy σ=256 (bajty) | 20000 | 1024 | KMP | 2.67 | 0.0677 | 10 | 20076 | 8.22e+03 |
| losowy σ=256 (bajty) | 20000 | 1024 | naiwny | 2.9 | 0.216 | 10 | 20077 | 32 |
| losowy σ=26 | 20000 | 4 | KMP | 2.63 | 0.207 | 10 | 20773 | 64 |
| losowy σ=26 | 20000 | 4 | naiwny | 2.94 | 0.605 | 10 | 20805 | 32 |
| losowy σ=26 | 20000 | 8 | KMP | 2.57 | 0.292 | 10 | 20761 | 96 |
| losowy σ=26 | 20000 | 8 | naiwny | 2.81 | 0.26 | 10 | 20795 | 32 |
| losowy σ=26 | 20000 | 16 | KMP | 2.53 | 0.0635 | 10 | 20779 | 160 |
| losowy σ=26 | 20000 | 16 | naiwny | 2.71 | 0.0632 | 10 | 20809 | 32 |
| losowy σ=26 | 20000 | 32 | KMP | 2.63 | 0.512 | 10 | 20791 | 288 |
| losowy σ=26 | 20000 | 32 | naiwny | 2.5 | 0.406 | 10 | 20823 | 32 |
| losowy σ=26 | 20000 | 64 | KMP | 2.24 | 0.656 | 10 | 20748 | 544 |
| losowy σ=26 | 20000 | 64 | naiwny | 2.12 | 0.0733 | 10 | 20774 | 32 |
| losowy σ=26 | 20000 | 128 | KMP | 2.18 | 0.113 | 10 | 20805 | 1.06e+03 |
| losowy σ=26 | 20000 | 128 | naiwny | 2.81 | 0.623 | 10 | 20826 | 32 |
| losowy σ=26 | 20000 | 256 | KMP | 2.13 | 0.234 | 10 | 20744 | 2.08e+03 |
| losowy σ=26 | 20000 | 256 | naiwny | 2.43 | 0.499 | 10 | 20778 | 32 |
| losowy σ=26 | 20000 | 512 | KMP | 2.63 | 0.324 | 10 | 20775 | 4.13e+03 |
| losowy σ=26 | 20000 | 512 | naiwny | 2.68 | 0.407 | 10 | 20793 | 32 |
| losowy σ=26 | 20000 | 1024 | KMP | 2.36 | 0.157 | 10 | 20751 | 8.22e+03 |
| losowy σ=26 | 20000 | 1024 | naiwny | 2.44 | 0.361 | 10 | 20762 | 32 |
| losowy σ=4 (DNA) | 20000 | 4 | KMP | 3.68 | 0.859 | 10 | 24944 | 768 |
| losowy σ=4 (DNA) | 20000 | 4 | naiwny | 3.68 | 0.245 | 10 | 26608 | 736 |
| losowy σ=4 (DNA) | 20000 | 8 | KMP | 3.85 | 0.285 | 10 | 25011 | 96 |
| losowy σ=4 (DNA) | 20000 | 8 | naiwny | 3.7 | 0.147 | 10 | 26675 | 32 |
| losowy σ=4 (DNA) | 20000 | 16 | KMP | 3.94 | 0.481 | 10 | 24992 | 160 |
| losowy σ=4 (DNA) | 20000 | 16 | naiwny | 4.18 | 1.51 | 10 | 26722 | 32 |
| losowy σ=4 (DNA) | 20000 | 32 | KMP | 3.7 | 0.438 | 10 | 24914 | 288 |
| losowy σ=4 (DNA) | 20000 | 32 | naiwny | 3.76 | 0.378 | 10 | 26625 | 32 |
| losowy σ=4 (DNA) | 20000 | 64 | KMP | 3.73 | 0.389 | 10 | 24816 | 544 |
| losowy σ=4 (DNA) | 20000 | 64 | naiwny | 3.65 | 0.373 | 10 | 26610 | 32 |
| losowy σ=4 (DNA) | 20000 | 128 | KMP | 3.86 | 0.895 | 10 | 24947 | 1.06e+03 |
| losowy σ=4 (DNA) | 20000 | 128 | naiwny | 3.65 | 0.13 | 10 | 26636 | 32 |
| losowy σ=4 (DNA) | 20000 | 256 | KMP | 3.65 | 0.812 | 10 | 24954 | 2.08e+03 |
| losowy σ=4 (DNA) | 20000 | 256 | naiwny | 3.72 | 0.426 | 10 | 26646 | 32 |
| losowy σ=4 (DNA) | 20000 | 512 | KMP | 3.8 | 0.295 | 10 | 24971 | 4.13e+03 |
| losowy σ=4 (DNA) | 20000 | 512 | naiwny | 3.4 | 0.542 | 10 | 26584 | 32 |
| losowy σ=4 (DNA) | 20000 | 1024 | KMP | 3.5 | 0.628 | 10 | 24760 | 8.22e+03 |
| losowy σ=4 (DNA) | 20000 | 1024 | naiwny | 3.15 | 0.332 | 10 | 26347 | 32 |

### Długości wzorców 4, 8, 24, 28 (n = 10⁶, dane typowe)

| zbiór | n | m | algorytm | mediana [ms] | IQR [ms] | powtórzenia | porównania / n | wystąpienia |
|---|---|---|---|---|---|---|---|---|
| naturalny EN | 1000000 | 4 | KMP | 138 | 18.5 | 10 | 1.18 | 2870 |
| naturalny EN | 1000000 | 4 | naiwny | 125 | 4.42 | 10 | 1.19 | 2870 |
| naturalny EN | 1000000 | 8 | KMP | 92.7 | 18.7 | 10 | 1.01 | 322 |
| naturalny EN | 1000000 | 8 | naiwny | 111 | 4.61 | 10 | 1.01 | 322 |
| naturalny EN | 1000000 | 24 | KMP | 154 | 29.9 | 10 | 1.19 | 7 |
| naturalny EN | 1000000 | 24 | naiwny | 128 | 4.29 | 10 | 1.2 | 7 |
| naturalny EN | 1000000 | 28 | KMP | 129 | 25.2 | 10 | 1.19 | 7 |
| naturalny EN | 1000000 | 28 | naiwny | 157 | 9.47 | 10 | 1.21 | 7 |
| naturalny PL | 1000000 | 4 | KMP | 89.6 | 5.16 | 10 | 1.02 | 160 |
| naturalny PL | 1000000 | 4 | naiwny | 117 | 3.05 | 10 | 1.02 | 160 |
| naturalny PL | 1000000 | 8 | KMP | 91.8 | 5.96 | 10 | 1.04 | 3 |
| naturalny PL | 1000000 | 8 | naiwny | 116 | 2.16 | 10 | 1.04 | 3 |
| naturalny PL | 1000000 | 24 | KMP | 106 | 2.26 | 10 | 1.04 | 3 |
| naturalny PL | 1000000 | 24 | naiwny | 126 | 24.1 | 10 | 1.04 | 3 |
| naturalny PL | 1000000 | 28 | KMP | 108 | 0.765 | 10 | 1.03 | 2 |
| naturalny PL | 1000000 | 28 | naiwny | 138 | 22.7 | 10 | 1.04 | 2 |
| losowy σ=2 | 1000000 | 4 | KMP | 206 | 40.3 | 10 | 1.44 | 62599 |
| losowy σ=2 | 1000000 | 4 | naiwny | 219 | 32.4 | 10 | 1.87 | 62599 |
| losowy σ=2 | 1000000 | 8 | KMP | 217 | 38.9 | 10 | 1.5 | 3896 |
| losowy σ=2 | 1000000 | 8 | naiwny | 213 | 29.1 | 10 | 1.99 | 3896 |
| losowy σ=2 | 1000000 | 24 | KMP | 214 | 41.9 | 10 | 1.46 | 2 |
| losowy σ=2 | 1000000 | 24 | naiwny | 180 | 30.4 | 10 | 2 | 2 |
| losowy σ=2 | 1000000 | 28 | KMP | 205 | 30.6 | 10 | 1.49 | 1 |
| losowy σ=2 | 1000000 | 28 | naiwny | 266 | 65.2 | 10 | 2 | 1 |
| losowy σ=256 (bajty) | 1000000 | 4 | KMP | 118 | 23.6 | 10 | 1 | 1 |
| losowy σ=256 (bajty) | 1000000 | 4 | naiwny | 162 | 18.8 | 10 | 1 | 1 |
| losowy σ=256 (bajty) | 1000000 | 8 | KMP | 128 | 24.8 | 10 | 1 | 1 |
| losowy σ=256 (bajty) | 1000000 | 8 | naiwny | 139 | 21.6 | 10 | 1 | 1 |
| losowy σ=256 (bajty) | 1000000 | 24 | KMP | 108 | 13.8 | 10 | 1 | 1 |
| losowy σ=256 (bajty) | 1000000 | 24 | naiwny | 152 | 19.5 | 10 | 1 | 1 |
| losowy σ=256 (bajty) | 1000000 | 28 | KMP | 123 | 12 | 10 | 1 | 1 |
| losowy σ=256 (bajty) | 1000000 | 28 | naiwny | 144 | 22.8 | 10 | 1 | 1 |
| losowy σ=26 | 1000000 | 4 | KMP | 121 | 11.4 | 10 | 1.04 | 1 |
| losowy σ=26 | 1000000 | 4 | naiwny | 112 | 4.39 | 10 | 1.04 | 1 |
| losowy σ=26 | 1000000 | 8 | KMP | 110 | 8.42 | 10 | 1.04 | 1 |
| losowy σ=26 | 1000000 | 8 | naiwny | 124 | 27.6 | 10 | 1.04 | 1 |
| losowy σ=26 | 1000000 | 24 | KMP | 138 | 23.7 | 10 | 1.04 | 1 |
| losowy σ=26 | 1000000 | 24 | naiwny | 145 | 10.6 | 10 | 1.04 | 1 |
| losowy σ=26 | 1000000 | 28 | KMP | 121 | 20.2 | 10 | 1.04 | 1 |
| losowy σ=26 | 1000000 | 28 | naiwny | 150 | 39.8 | 10 | 1.04 | 1 |
| losowy σ=4 (DNA) | 1000000 | 4 | KMP | 172 | 19.7 | 10 | 1.25 | 3946 |
| losowy σ=4 (DNA) | 1000000 | 4 | naiwny | 147 | 8.34 | 10 | 1.33 | 3946 |
| losowy σ=4 (DNA) | 1000000 | 8 | KMP | 142 | 3.91 | 10 | 1.23 | 15 |
| losowy σ=4 (DNA) | 1000000 | 8 | naiwny | 139 | 24 | 10 | 1.33 | 15 |
| losowy σ=4 (DNA) | 1000000 | 24 | KMP | 159 | 19.3 | 10 | 1.25 | 1 |
| losowy σ=4 (DNA) | 1000000 | 24 | naiwny | 144 | 29 | 10 | 1.33 | 1 |
| losowy σ=4 (DNA) | 1000000 | 28 | KMP | 203 | 46.1 | 10 | 1.25 | 1 |
| losowy σ=4 (DNA) | 1000000 | 28 | naiwny | 145 | 18.8 | 10 | 1.33 | 1 |

### Nachylenia prostej na skali log-log

| względem | zbiór | algorytm | nachylenie log-log |
|---|---|---|---|
| m | wzorzec wszędzie | KMP | 0.05 |
| m | wzorzec wszędzie | naiwny | 0.99 |
| m | pesymistyczny KMP | KMP | 0.01 |
| m | pesymistyczny KMP | naiwny | 0.92 |
| m | pesymistyczny naiwny | KMP | 0.01 |
| m | pesymistyczny naiwny | naiwny | 1.01 |
| m | naturalny EN | KMP | 0.09 |
| m | naturalny EN | naiwny | 0.03 |
| m | naturalny PL | KMP | 0.04 |
| m | naturalny PL | naiwny | 0.04 |
| m | losowy σ=2 | KMP | 0.01 |
| m | losowy σ=2 | naiwny | -0.02 |
| m | losowy σ=256 (bajty) | KMP | 0.04 |
| m | losowy σ=256 (bajty) | naiwny | -0.01 |
| m | losowy σ=26 | KMP | -0.02 |
| m | losowy σ=26 | naiwny | -0.02 |
| m | losowy σ=4 (DNA) | KMP | -0.01 |
| m | losowy σ=4 (DNA) | naiwny | -0.03 |
| n | wzorzec wszędzie | KMP | 0.99 |
| n | wzorzec wszędzie | naiwny | 1.01 |
| n | pesymistyczny KMP | KMP | 1.01 |
| n | pesymistyczny KMP | naiwny | 1.03 |
| n | pesymistyczny naiwny | KMP | 0.97 |
| n | pesymistyczny naiwny | naiwny | 0.99 |
| n | naturalny EN | KMP | 1.02 |
| n | naturalny EN | naiwny | 1.01 |
| n | naturalny PL | KMP | 1.04 |
| n | naturalny PL | naiwny | 1.01 |
| n | losowy σ=2 | KMP | 0.97 |
| n | losowy σ=2 | naiwny | 0.99 |
| n | losowy σ=256 (bajty) | KMP | 1.03 |
| n | losowy σ=256 (bajty) | naiwny | 1.03 |
| n | losowy σ=26 | KMP | 1.00 |
| n | losowy σ=26 | naiwny | 1.01 |
| n | losowy σ=4 (DNA) | KMP | 1.04 |
| n | losowy σ=4 (DNA) | naiwny | 1.00 |

## Rozrzut między maszynami

Wyniki tylko z jednej maszyny – rozrzutu nie da się jeszcze policzyć.
