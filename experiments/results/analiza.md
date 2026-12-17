# Wyniki i analiza (M5 R8, R9)

> Wszystkie liczby pochodzą z pliku `raw_edvard.csv` (pomiar z 11.12.2026;
> eksperyment z długościami wzorców 4, 8, 24, 28 – z 17.12.2026).
> Pełne tabele: [`tabele.md`](tabele.md), dane zbiorcze: [`summary.csv`](summary.csv).
> Gdy dojdą pliki `raw_<imie>.csv` z innych maszyn, wystarczy ponownie
> uruchomić `python -m experiments.analyze` – tabele i wykresy odświeżą się same.

## 1. Środowisko i metodyka

| Parametr | Wartość |
|---|---|
| Maszyna | `edvard`: AMD Ryzen 7 3750H, 8 rdzeni logicznych, 15,4 GB RAM |
| System / interpreter | Windows 11 (10.0.22631), CPython 3.14.0 |
| Benchmark referencyjny | 26,8 ms (pętla porównująca 10⁶ znaków) |
| Pomiar czasu | `time.perf_counter_ns`, 1 przebieg rozgrzewkowy, 10 powtórzeń, wyłączony GC |
| Statystyka | mediana i IQR (rozstęp międzykwartylowy) z 10 powtórzeń |
| Porównania znaków | liczniki z `src/utils.py`, liczone w osobnym przebiegu |
| Pamięć | `tracemalloc` – szczytowa dodatkowa pamięć w trakcie wywołania, osobny przebieg |
| Ziarno | `2025`, osobne dla każdego punktu siatki (`random.Random(f"2025-{zbiór}-{n}-{m}")`) |
| Czas całego pomiaru | 268 s, 118 punktów siatki, 2360 surowych wierszy |

**Siatka parametrów** (wersja ograniczona, uzgodniona w zespole):

- czas w funkcji n: m = 16, n ∈ {10³, 10⁴, 10⁵, 10⁶}, dodatkowo n = 10⁷ dla tekstu losowego σ = 26,
- czas i pamięć w funkcji m: n = 20 000, m ∈ {4, 8, 16, …, 1024},
- limit dla naiwnego w przypadkach pesymistycznych: (n − m + 1)·m ≤ 2·10⁷ porównań
  (w tej siatce żaden punkt go nie przekroczył; przy n = 10⁷ i m = 1024 jeden
  przebieg trwałby wiele godzin).

**Zbiory:** losowy jednostajny σ ∈ {2, 4, 26, 256}, naturalny PL („Pan Tadeusz”)
i EN („Alicja w Krainie Czarów”), trzy przypadki pesymistyczne (`naive_worst`:
T = aⁿ, P = aᵐ⁻¹b; `all_matches`: T = aⁿ, P = aᵐ; `kmp_worst`: T = (aᵐ⁻¹c)*, P = aᵐ⁻¹b).
Zbiór 3 (scenariusze bezpieczeństwa: logi, ruch sieciowy) nie był jeszcze
dostępny w repozytorium i nie został zmierzony.

**Normalizacja:** czas_znormalizowany = czas / czas_benchmarku_referencyjnego.
Wynik jest bez jednostek („ile razy dłużej niż zadanie wzorcowe na tej samej
maszynie”), więc nadaje się do porównywania różnych komputerów.

**Rozrzut pomiarów:** mediana względnego IQR (IQR / mediana) wynosi 7,8%;
w 15% punktów przekracza 20% – są to głównie krótkie pomiary (pojedyncze
milisekundy), w których przeszkadza system operacyjny. Dlatego raportujemy
medianę, a nie średnią.

## 2. Wykresy

### Czas w funkcji n (stałe m = 16)

![Czas w funkcji n](../../plots/czas_od_n.png)

### Czas w funkcji m (stałe n = 20 000)

![Czas w funkcji m](../../plots/czas_od_m.png)

### Wpływ rozmiaru alfabetu i typu danych (n = 10⁶, m = 16)

![Alfabet i typ danych](../../plots/alfabet_i_typ_danych.png)

### Przypadek pesymistyczny – naiwny O(n·m) vs KMP O(n+m)

![Przypadek pesymistyczny](../../plots/przypadek_pesymistyczny.png)

### Pamięć w funkcji m

![Pamięć](../../plots/pamiec_od_m.png)

### Czasy z różnych maszyn przed i po normalizacji

![Maszyny](../../plots/maszyny_normalizacja.png)

## 3. Tabele zbiorcze (wybór)

**Przypadki pesymistyczne, n = 20 000:**

| Zbiór | m | KMP [ms] | naiwny [ms] | naiwny / KMP | porównania KMP | porównania naiwny |
|---|---:|---:|---:|---:|---:|---:|
| pesymistyczny naiwny | 4 | 5,17 | 7,12 | 1,4× | 39 997 | 79 988 |
| pesymistyczny naiwny | 64 | 6,43 | 89,1 | 14× | 39 937 | 1 275 968 |
| pesymistyczny naiwny | 1024 | 5,55 | 1 880 | 339× | 38 977 | 19 432 448 |
| wzorzec wszędzie | 1024 | 3,95 | 1 850 | 468× | 20 000 | 19 432 448 |
| pesymistyczny KMP | 1024 | 5,82 | 837 | 144× | 39 437 | 9 856 240 |

**Dane typowe, n = 10⁶, m = 16** (mediana z 10 powtórzeń, w nawiasie IQR):

| Zbiór | KMP [ms] | naiwny [ms] | porównania / znak KMP | porównania / znak naiwny | teoria naiwny 1/(1−p) |
|---|---:|---:|---:|---:|---:|
| losowy σ = 2 | 202 (12) | 210 (7,7) | 1,44 | 2,00 | 2,00 |
| losowy σ = 4 (DNA) | 181 (34) | 170 (20) | 1,25 | 1,33 | 1,33 |
| losowy σ = 26 | 134 (27) | 128 (17) | 1,04 | 1,04 | 1,04 |
| losowy σ = 256 (bajty) | 131 (37) | 140 (24) | 1,00 | 1,00 | 1,004 |
| naturalny PL | 115 (14) | 126 (7,3) | 1,03 | 1,03 | – |
| naturalny EN | 104 (16) | 127 (3,6) | 1,07 | 1,10 | – |
| losowy σ = 26, n = 10⁷ | 1 120 (56) | 1 200 (48) | 1,04 | 1,04 | 1,04 |

**Długości wzorców 4, 8, 24, 28 na danych typowych, n = 10⁶** (mediana z 10 powtórzeń,
w nawiasie IQR; teoria dla naiwnego na danych losowych: (1 − pᵐ)/(1 − p), p = 1/σ):

| Zbiór | m | KMP [ms] | naiwny [ms] | porównania / znak KMP | porównania / znak naiwny | teoria naiwny |
|---|---:|---:|---:|---:|---:|---:|
| losowy σ = 2 | 4 | 206 (40) | 219 (32) | 1,44 | 1,87 | 1,875 |
| losowy σ = 2 | 8 | 217 (39) | 213 (29) | 1,50 | 1,99 | 1,992 |
| losowy σ = 2 | 24 | 214 (42) | 180 (30) | 1,46 | 2,00 | 2,000 |
| losowy σ = 2 | 28 | 205 (31) | 266 (65) | 1,49 | 2,00 | 2,000 |
| losowy σ = 4 | 4 | 172 (20) | 147 (8,3) | 1,25 | 1,33 | 1,328 |
| losowy σ = 4 | 8 | 142 (3,9) | 139 (24) | 1,23 | 1,33 | 1,333 |
| losowy σ = 4 | 24 | 159 (19) | 144 (29) | 1,25 | 1,33 | 1,333 |
| losowy σ = 4 | 28 | 203 (46) | 145 (19) | 1,25 | 1,33 | 1,333 |
| losowy σ = 26 | 4 | 121 (11) | 112 (4,4) | 1,04 | 1,04 | 1,040 |
| losowy σ = 26 | 8 | 110 (8,4) | 124 (28) | 1,04 | 1,04 | 1,040 |
| losowy σ = 26 | 24 | 138 (24) | 145 (11) | 1,04 | 1,04 | 1,040 |
| losowy σ = 26 | 28 | 121 (20) | 150 (40) | 1,04 | 1,04 | 1,040 |
| losowy σ = 256 | 4 | 118 (24) | 162 (19) | 1,00 | 1,00 | 1,004 |
| losowy σ = 256 | 8 | 128 (25) | 139 (22) | 1,00 | 1,00 | 1,004 |
| losowy σ = 256 | 24 | 108 (14) | 152 (20) | 1,00 | 1,00 | 1,004 |
| losowy σ = 256 | 28 | 123 (12) | 144 (23) | 1,00 | 1,00 | 1,004 |
| naturalny PL | 4 | 90 (5,2) | 117 (3,0) | 1,02 | 1,02 | – |
| naturalny PL | 8 | 92 (6,0) | 116 (2,2) | 1,04 | 1,04 | – |
| naturalny PL | 24 | 106 (2,3) | 126 (24) | 1,04 | 1,04 | – |
| naturalny PL | 28 | 108 (0,8) | 138 (23) | 1,03 | 1,04 | – |
| naturalny EN | 4 | 138 (18) | 125 (4,4) | 1,18 | 1,19 | – |
| naturalny EN | 8 | 93 (19) | 111 (4,6) | 1,01 | 1,01 | – |
| naturalny EN | 24 | 154 (30) | 128 (4,3) | 1,19 | 1,20 | – |
| naturalny EN | 28 | 129 (25) | 157 (9,5) | 1,19 | 1,21 | – |

Wnioski z tego eksperymentu:

- **Liczba porównań nie zależy od długości wzorca** (poza σ = 2 i m = 4). Na danych
  losowych zgadza się z teorią z dokładnością do 0,01. Dla σ = 2 i m = 4 naiwny robi
  1,87 zamiast 2,00 porównania na znak, bo na każdej pozycji porównuje najwyżej m znaków,
  a przy m = 4 ten limit często zatrzymuje porównywanie – wzór (1 − pᵐ)/(1 − p) przewiduje 1,875.
- **KMP oszczędza porównania tylko przy małym alfabecie:** dla σ = 2 robi ok. 1,45–1,50
  porównania na znak zamiast 2,00, dla σ = 4 – 1,25 zamiast 1,33. Dla σ = 26, σ = 256
  i tekstu naturalnego liczby porównań obu algorytmów są praktycznie równe.
- **Czasy są zbliżone i bez stałego zwycięzcy:** KMP był szybszy w 15 z 24 punktów,
  ale różnice zwykle mieszczą się w rozrzucie (IQR sięga 20–30%). Dla tekstu angielskiego
  m = 4, 24 i 28 dają ok. 1,19 porównania na znak, a m = 8 – 1,01, bo zależy to od tego,
  jak częste w tekście są pierwsze litery wylosowanego wzorca.
- W dniu tego pomiaru benchmark referencyjny trwał 23,6 ms zamiast 26,8 ms (inne
  obciążenie systemu), więc czasy z tej tabeli porównujemy między sobą, a z wcześniejszymi
  – tylko po normalizacji. To dobrze pokazuje, po co jest normalizacja.

## 4. Porównanie z teorią (dopasowanie prostej na skali log-log)

Jeżeli czas t rośnie jak xᵏ, to na skali log-log punkty leżą na prostej
o nachyleniu k. Nachylenie ≈ 1 oznacza wzrost liniowy, ≈ 0 – brak zależności.

| Zależność | Zbiór | KMP | naiwny | Teoria |
|---|---|---:|---:|---|
| od n (m = 16) | wszystkie 9 zbiorów | 0,97 – 1,04 | 0,99 – 1,03 | oba liniowe w n przy stałym m |
| od m (n = 20 000) | pesymistyczny naiwny | 0,01 | 1,01 | KMP: 0, naiwny: 1 |
| od m | wzorzec wszędzie | 0,05 | 0,99 | KMP: 0, naiwny: 1 |
| od m | pesymistyczny KMP | 0,01 | 0,92 | KMP: 0, naiwny: ≈1 |
| od m | losowe i naturalne | −0,02 – 0,09 | −0,03 – 0,04 | oba ≈ 0 |

Wnioski:

- **KMP jest liniowy w n i praktycznie niezależny od m** we wszystkich zbiorach
  – zgodnie z O(n + m). Liczba porównań nigdy nie przekroczyła 2n
  (maksimum: 1 999 985 porównań dla n = 10⁶ w `naive_worst`, czyli 2n − m + 1).
- **Naiwny jest liniowy w m tylko w przypadkach pesymistycznych** (nachylenie
  ≈ 1), a liczba porównań zgadza się z wzorem (n − m + 1)·m co do jednego
  porównania (np. m = 1024: 19 432 448).
- `kmp_worst` daje dokładnie przewidywane (2m − 1)/m porównań na znak
  (1,94 dla m = 16) – granica 2n jest osiągalna, ale nieprzekraczalna.
- Na danych losowych naiwny robi średnio 1/(1 − p) porównań na pozycję
  (p = 1/σ), co pomiar potwierdza z dokładnością do 0,01 dla każdego σ.

## 5. Kiedy KMP wygrywa, a kiedy różnica jest pomijalna

**KMP wygrywa wyraźnie**, gdy dane pozwalają na długie częściowe dopasowania:
tekst i wzorzec z powtarzającymi się fragmentami (`aaaa…`), wzorzec występujący
wiele razy, mały alfabet przy długim wzorcu. Przewaga rośnie liniowo z m:
od 1,4× przy m = 4 do 339× przy m = 1024 (n = 20 000). Dla n = 10⁶ i m = 16
naiwny jest 4,5× wolniejszy (1 190 vs 267 ms).

**Różnica jest pomijalna**, gdy znaki rzadko się zgadzają:

- duży alfabet (σ = 26, 256): obaj robią ≈ 1,0 porównania na znak, czasy
  różnią się o mniej niż IQR; dla σ = 26 naiwny bywa nawet nieco szybszy
  (128 vs 134 ms), bo jedna iteracja KMP w Pythonie jest droższa (tablica LPS,
  dwa indeksy, więcej rozgałęzień),
- tekst naturalny: 1,03–1,10 porównania na znak u obu; KMP szybszy o 9–18%,
- mały alfabet losowy (σ = 2): KMP robi 28% mniej porównań (1,44 vs 2,00),
  ale czas jest tylko o 4% krótszy – oszczędność zjada narzut interpretera.

Wniosek: **na typowych danych wybór algorytmu nie ma znaczenia praktycznego;
ma znaczenie w najgorszym przypadku**, a ten w bezpieczeństwie wybiera atakujący.

## 6. Znaczenie dla bezpieczeństwa: odporność na ataki złożonościowe (DoS)

System detekcji (IDS/IPS, antywirus, DLP) przegląda dane, których treść
kontroluje potencjalny atakujący. Jeżeli silnik używa algorytmu naiwnego,
atakujący może wysłać dane typu `aaaa…a` przy regule z sygnaturą `aaa…ab`.
W naszych pomiarach dla sygnatury długości 1024 jeden fragment 20 kB danych
analizowany jest 1,9 s zamiast 5,6 ms – **339 razy dłużej**. Dla systemu
analizującego ruch w czasie rzeczywistym oznacza to przepełnienie kolejek,
gubienie pakietów lub przepuszczanie ruchu bez kontroli, czyli utratę
**dostępności** (atrybut „A” w triadzie CIA, zabezpieczenie A.8.16 ISO/IEC 27001).

KMP wykonuje najwyżej 2n porównań niezależnie od danych – w pomiarze czas dla
n = 20 000 wynosił 1,7–6,5 ms dla **każdego** zbioru i każdego m. Atakujący nie
jest w stanie dobrać danych spowalniających detektor ponad tę granicę, więc
sam mechanizm ochrony nie staje się celem ataku DoS. Dodatkowo KMP nie cofa się
w tekście, więc może przetwarzać strumień pakietów bez buforowania i wykrywać
sygnatury rozcięte między pakietami.

Pamięć KMP rośnie liniowo z m i jest niewielka: ok. 8 B na znak wzorca
(8,2 kB dla m = 1024); naiwny nie potrzebuje dodatkowej pamięci (32 B). Gdy
wzorzec występuje bardzo często, dominuje lista wyników (≈ 800 kB dla 20 000
wystąpień) – identyczna u obu algorytmów. Pamięć nie jest więc wektorem ataku
specyficznym dla KMP, ale liczba zgłaszanych wystąpień powinna być ograniczona.

## 7. Skuteczność standaryzacji środowiska

Na razie dostępne są wyniki tylko z jednej maszyny, więc rozrzutu między
maszynami nie da się jeszcze policzyć. Procedura jest gotowa: każda osoba
uruchamia `python -m experiments.run_benchmark --machine <imie>`, a
`analyze.py` liczy współczynnik zmienności (odchylenie standardowe / średnia)
median czasu między maszynami przed i po normalizacji i zapisuje go w
`tabele.md`. Normalizacja działa dobrze, jeśli współczynnik po normalizacji
jest wyraźnie mniejszy niż przed.

Niezależną od sprzętu miarą pozostaje liczba porównań znaków – jest
deterministyczna i identyczna na każdej maszynie.

## 8. Ograniczenia i możliwe rozszerzenia

**Ograniczenia:**

- **Jeden wzorzec naraz.** Prawdziwe systemy (Snort, ClamAV) sprawdzają
  tysiące sygnatur jednocześnie; KMP musiałby przejść tekst osobno dla każdej.
- **Narzut interpretera.** W Pythonie koszt jednej iteracji pętli jest
  wielokrotnie większy niż porównania znaku, więc różnice w czasie są mniejsze
  niż różnice w liczbie porównań. Dla porównania: wbudowane `str.find`
  (napisane w C) znajduje wzorzec aᵐ⁻¹b (m = 1024) w aⁿ (n = 20 000)
  w 0,07 ms, a nasza implementacja KMP w ok. 6,9 ms – ok. 100 razy wolniej.
- **Rozmiar próby.** 10 powtórzeń na punkt, jedna maszyna, ograniczona siatka
  (n ≤ 10⁶, poza jednym punktem 10⁷); krótkie pomiary mają duży rozrzut.
- **Korpusy naturalne** to po jednej książce, powtarzanej dla n większego niż
  jej długość (~0,4 mln znaków).
- **Brak zbioru 3** (logi, ruch sieciowy) w tej serii pomiarów.
- `tracemalloc` mierzy tylko alokacje Pythona, a nie całkowite zużycie
  pamięci procesu.

**Możliwe rozszerzenia:**

- **Aho-Corasick** – uogólnienie KMP na wiele wzorców: jeden przebieg przez
  tekst w czasie O(n + Σm + liczba wystąpień), stosowany w Snort/Suricata
  i ClamAV.
- Boyer-Moore / Horspool dla długich wzorców i dużych alfabetów (podliniowe
  w praktyce, ale w podstawowej wersji O(n·m) w najgorszym przypadku).
- Implementacja w języku kompilowanym (C/Rust) lub jako moduł rozszerzający,
  żeby zmierzyć algorytm, a nie interpreter.
- Pomiary na większej liczbie maszyn i w kontenerze Docker z ograniczeniem CPU.

## 9. Jak powtórzyć pomiary

Z katalogu głównego repozytorium, po `pip install -r requirements.txt`:

```bash
python -m experiments.run_benchmark --machine <imie>
```

```bash
python -m experiments.analyze
```

Pierwsze polecenie trwa ok. 5 minut i zapisuje `experiments/results/raw_<imie>.csv`;
drugie generuje tabele i wykresy ze wszystkich plików `raw_*.csv`.
