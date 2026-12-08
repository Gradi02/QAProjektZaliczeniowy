# Zarządzanie jakością systemu VChess


**Autor:** Adrian Nowowiejski

## 1. Opis systemu lub funkcji

### 1.1. Przedmiot projektu

Przedmiotem projektu jest ocena i zaplanowanie jakości systemu VChess - aplikacji umożliwiającej rozgrywanie partii szachowych w przeglądarce, w tym wydawanie poleceń głosowych w języku polskim. System składa się z interfejsu webowego oraz współpracujących usług backendowych uruchamianych w kontenerach Docker.

Zakres niniejszego opracowania obejmuje przede wszystkim jakość obsługi partii i głosowego wykonywania ruchów: od nagrania polecenia, przez rozpoznanie i interpretację, do zatwierdzenia oraz wykonania legalnego ruchu. Dodatkowe funkcje objęte opisem to gra z komputerowym przeciwnikiem, analiza pozycji i przechowywanie danych partii.

**Środowisko oceny:**
- Windows 11
- Przeglądarka Brave
- Aplikacja uruchamiana jest w kontenerach Docker

### 1.2. Cel systemu

Celem VChess jest umożliwienie użytkownikowi rozgrywania partii szachowej z użyciem interfejsu przeglądarkowego oraz poleceń głosowych. System ma rozpoznać wypowiedziane polecenie, powiązać je z ruchem możliwym w aktualnej pozycji i pozwolić użytkownikowi potwierdzić albo odrzucić proponowany ruch. Dzięki temu użytkownik może obsługiwać rozgrywkę bez konieczności ręcznego wybierania pól na planszy.

Aplikacja udostępnia ponadto tryb freeplay, tryb gry z AI, historię partii oraz analizę pozycji za pomocą silnika Stockfish.

**Cel jakościowy projektu:** 
- Ocena jakości logiki jednostek systemu
- Ocena jakości integracji systemu
- Ocena jakości doświadczeń użytkownika aplikacji 
- Zdiagnozowanie potencjalnych problemów i defektów projektu
- Ocena jakości dostępności dla osób ze wskazanymi niepełnosprawnościami motorycznymi

### 1.3. Główni użytkownicy i interesariusze

| Użytkownik / interesariusz | Potrzeby i oczekiwania |
|---|---|
| Gracz | Czytelna plansza, poprawne wykonywanie ruchów, informacja o stanie partii, intuicyjne sterowanie i kontrola nad aplikacją, możliwość wygodnego korzystania wyłącznie przy użyciu interfejsu głosowego, dobra jakość rozpoznawania poleceń w różnych warunkach otoczenia |
| Osoba oceniająca projekt | Jasno zdefiniowane wymagania jakościowe, kryteria akceptacji, ryzyka i dowody z testów. |
| Autor / osoba utrzymująca system | Możliwość modularnego uruchomienia usług, diagnozowania błędów i rozwijania aplikacji, możliwość 'prostego' wdrożenia produkcyjnego aplikacji |

### 1.4. Podstawowy sposób działania

1. Użytkownik uruchamia aplikację webową, loguje się na swoje konto i rozpoczyna nową partię lub wybiera dostępną nieukończoną partię.
![alt text](image-1.png)

2. Wybiera tryb gry: swobodną rozgrywkę między ludźmi albo rozgrywkę z AI. W trybie AI może grać białymi lub czarnymi.
3. Użytkownik zezwala przeglądarce na dostęp do mikrofonu i wypowiada ruch. Frontend przesyła nagranie do usługi rozpoznawania mowy Vosk.
![alt text](image-2.png)

4. Rozpoznany tekst trafia do usługi gry. Parser interpretuje polecenie w kontekście bieżącej pozycji i sprawdza możliwe ruchy.
5. Jeśli system dopasuje jeden ruch, pokazuje go do potwierdzenia. Jeśli polecenie jest niejednoznaczne lub nie pasuje do legalnego ruchu, informuje o tym użytkownika i nie wykonuje ruchu.
6. Po potwierdzeniu backend wykonuje ruch, aktualizuje pozycję i historię partii. Zakończenie partii jest sygnalizowane w interfejsie.
7. W trybie AI ruch przeciwnika wyznacza silnik Stockfish. W trybie swobodnym dostępna jest analiza pozycji.

![alt text](image.png)

### 1.5. Granice systemu i założenia

**W zakresie projektu:** interfejs przeglądarkowy, obsługa partii, rozpoznawanie i interpretowanie poleceń głosowych, walidacja legalności ruchu, potwierdzanie ruchu, tryb AI, konta i logowanie, analiza Stockfish oraz zapis i odczyt danych partii w bazie Firebase, dostępność dla osób z określonymi niepełnosprawnościami motorycznymi.

**Poza zakresem / ograniczenia do potwierdzenia:** gra przez Internet między zdalnymi użytkownikami, działanie w chmurze, porównanie silników szachowych.

System wymaga uruchomionych usług backendowych i frontendu. Rozpoznawanie mowy korzysta z lokalnego modelu Vosk; jakość wyniku może zależeć od mikrofonu, hałasu, akcentu, wymowy oraz treści polecenia. Dostęp do mikrofonu wymaga zgody użytkownika w przeglądarce.

## 2. Wymagania jakościowe

W tabeli poniżej umieszczono propozycje wymagań jakościowych dla aplikacji. W kolumnie „Weryfikacja” wskazano, jak zebrać dowód spełnienia wymagania.

| ID | Cecha jakościowa | Wymaganie jakościowe | Weryfikacja |
|---|---|---|---|
| JAK-01 | Poprawność funkcjonalna | System wykonuje wyłącznie ruchy legalne w bieżącej pozycji i aktualizuje planszę oraz historię zgodnie z wykonanym ruchem. | Testy funkcjonalne backendu i scenariusze gry; kontrola odpowiedzi API, FEN i historii. |
| JAK-02 | Poprawność rozpoznawania poleceń | W ustalonym zbiorze polskich nagrań system poprawnie rozpoznaje polecenie i proponuje zamierzony legalny ruch. | Test na przygotowanym zbiorze nagrań; porównanie wyniku z oczekiwanym ruchem. Należy opisać warunki nagrania. |
| JAK-03 | Bezpieczeństwo wykonania ruchu | Ruch rozpoznany z mowy nie jest wykonywany bez potwierdzenia użytkownika. Polecenie niejednoznaczne lub nielegalne nie zmienia stanu partii. | Testy scenariuszy potwierdzenia, odrzucenia, niejednoznaczności i ruchu nielegalnego; kontrola stanu partii przed i po. |
| JAK-04 | Użyteczność | Użytkownik otrzymuje zrozumiałą informację o rozpoznanym poleceniu, proponowanym ruchu, błędzie lub zakończeniu partii; co najmniej 80% osób testujących wykonuje podstawowy scenariusz bez pomocy osoby z zewnątrz. | Test użyteczności z udziałem co najmniej 5 użytkowników; ankieta lub lista obserwacji oraz sprawdzenie liczby wykonanych zadań bez pomocy. |
| JAK-05 | Wydajność | Rozpoznanie i przedstawienie propozycji ruchu następuje w czasie nie dłuższym niż 5 sekund dla co najmniej 90% z 50 prób w środowisku lokalnym z wykorzystaniem modelu Vosk i przeglądarki Brave. | Pomiar czasu od wysłania nagrania do wyświetlenia propozycji; raport z 50 prób zawierający wyniki, medianę, odsetek prób mieszczących się w progu i opis środowiska. |
| JAK-06 | Niezawodność | Błąd mikrofonu, niepoprawny format nagrania lub niedostępność usługi nie powodują cichego wykonania ruchu ani utraty poprawnego stanu partii. | Testy błędów i niedostępności usług; sprawdzenie komunikatu oraz stanu gry po błędzie. |
| JAK-07 | Trwałość danych | Po ponownym pobraniu stanu zapisanej partii system odtwarza jej pozycję i historię zgodną z wykonanymi ruchami. | Test Integracyjny utworzenia partii, wykonania ruchów, ponownego odczytu oraz restartu usług. |
| JAK-08 | Kompatybilność i wdrażalność | Aplikację można uruchomić zgodnie z instrukcją w obsługiwanym środowisku Docker, a interfejs działa w uzgodnionej przeglądarce Brave na Windows 11. | Próba uruchomienia według README oraz test w przeglądarce Brave. |
| JAK-09 | Bezpieczeństwo dostępu | Model wdrożenia jest lokalny/prototypowy: usługi działają na komputerze deweloperskim w sieci lokalnej, a dostęp do API i danych dotyczy wyłącznie użytkownika i usług aplikacji. Należy ocenić CORS, uwierzytelnianie Firebase, dostęp do baz danych oraz komunikację między kontenerami. | Przegląd konfiguracji, analiza zabezpieczeń i testy zgodne z przyjętym zakresem bezpieczeństwa. |

### 2.1. Priorytety wymagań

| Priorytet | Znaczenie | Wymagania |
|---|---|---|
| Wysoki | Niezbędne dla poprawnego i bezpiecznego przebiegu partii. | JAK-01, JAK-03, JAK-09 |
| Średni | Istotne dla wygody, akceptacji użytkownika i stabilności działania. | JAK-02, JAK-04, JAK-06 |
| Niski / dodatkowy | Rozszerza jakość, wydajność i gotowość wdrożeniową poza podstawowy przepływ. | JAK-05, JAK-07, JAK-08 |

**Uzasadnienie priorytetów:**

Wymagania JAK-01 i JAK-03 mają najwyższy priorytet, ponieważ w systemie szachowym każda decyzja o wykonaniu ruchu musi być zgodna z aktualną pozycją, a ruch nie może zostać wykonany bez świadomej akcji użytkownika. To bezpośrednio wpływa na poprawność partii i bezpieczeństwo użytkowania. JAK-09 otrzymuje wysoki priorytet, ponieważ aplikacja wykorzystuje uwierzytelnianie Firebase oraz interakcję usług backendowych; w modelu lokalnym/ prototypowym ważne jest ograniczenie dostępu do API i danych.

Wymagania JAK-02, JAK-04 i JAK-06 mają priorytet średni, bo decydują o jakości interakcji użytkownika z systemem głosowym, czytelności komunikatów i odporności na błędy mikrofonu lub niedostępność usługi. Są istotne dla sprawności użytkowania, choć nie zastępują podstawowej poprawności logiki gry.

Wymagania JAK-05, JAK-07 i JAK-08 mają priorytet niski, jako że wspierają wygodę użytkowania, trwałość danych i łatwość uruchomienia, ale nie blokują podstawowego działania aplikacji. W praktyce ich spełnienie poprawia wiarygodność systemu, lecz nie zastępuje testów funkcjonalnych i bezpieczeństwa głównego przepływu rozgrywki.

### 2.2. Zakres i ograniczenia oceny jakości

**Zakres oceny:**

Ocena obejmuje główne funkcje systemu VChess: interfejs webowy, logikę partii szachowej, walidację legalności ruchów, rozpoznawanie poleceń głosowych w języku polskim, mechanizm potwierdzania ruchu, zapis i odczyt historii partii, tryb gry z komputerowym przeciwnikiem oraz analizę pozycji z wykorzystaniem Stockfish. W ocenie uwzględniono również zgodność działania aplikacji z instrukcją uruchomienia w środowisku Docker oraz poprawność obsługi błędów związanych z mikrofonem, usługą Vosk i stanem gry.

**Ograniczenia:**

Ocena nie ma charakteru pełnej certyfikacji jakości dla wszystkich środowisk użytkownika, ponieważ testy będą przeprowadzane w określonym środowisku lokalnym (Windows 11 + Brave + Docker). Nie da się rzetelnie uogólnić wyników rozpoznawania mowy na wszystkie mikrofony, akcenty, poziomy hałasu i typy sprzętu; podobnie wydajność i czas odpowiedzi należy traktować jako wynik dla konkretnej konfiguracji. Nie oceniano również bezpieczeństwa infrastruktury chmurowej ani porównania silników szachowych poza zastosowanym w projekcie zestawem funkcjonalnym, ponieważ projekt jest prototypem lokalnym i nie zakłada publicznego wdrożenia produkcyjnego.

## 3. Kryteria akceptacji

Kryterium akceptacji określa mierzalny warunek, na podstawie którego można stwierdzić, czy wymaganie jest spełnione.

| ID kryterium | Powiązane wymaganie | Warunek akceptacji | Sposób pomiaru / dowód |
|---|---|---|---|
| AK-01 | JAK-01 | We wszystkich przygotowanych przypadkach legalny ruch zostaje wykonany, a nielegalny odrzucony bez zmiany pozycji ani historii. | Co najmniej 100 przypadków (minimum 50 legalnych i 50 nielegalnych), uzupełnionych przypadkami reguł specjalnych: roszada, promocja, bicie w przelocie oraz pozycja zakończona. Dla każdego przypadku zapisać wejście, odpowiedź i FEN/historię przed i po; cel: 100% zgodności w tym zestawie. |
| AK-02 | JAK-02 | System poprawnie rozpoznaje zamierzony ruch w co najmniej 9 z 10 nagrań testowych z poleceniami zdefiniowanymi w zakresie projektu. | Zestaw nagrań z oczekiwanym tekstem/ruchami; raport skuteczności i opis warunków nagrania. |
| AK-03 | JAK-03 | W każdym przypadku wymagającym potwierdzenia ruch pozostaje niewykonany do chwili zatwierdzenia; odrzucenie anuluje propozycję. | Testy jednostkowe osobno dla potwierdzenia, odrzucenia i braku decyzji; porównanie historii partii. Cel: 100% poprawnych wyników. |
| AK-04 | JAK-03 | Dla polecenia niejednoznacznego, błędnego lub bez legalnego dopasowania system wyświetla komunikat i nie zmienia pozycji ani historii. | Co najmniej 20 przypadków: minimum 10 niejednoznacznych i 10 błędnych/bez dopasowania; kontrola komunikatu oraz FEN i historii przed/po. Cel: brak wykonania ruchu we wszystkich przypadkach. |
| AK-05 | JAK-04 | Co najmniej 4 z 5 osób testujących samodzielnie wykonuje scenariusz rozpoczęcia partii i zatwierdzenia ruchu oraz ocenia komunikaty jako zrozumiałe. | Obserwacja 5 osób innych niż autor; dla każdej zapisać wykonane zadania, potrzebne podpowiedzi i ocenę zrozumiałości komunikatów. |
| AK-06 | JAK-05 | Czas obsługi polecenia od wysłania nagrania do pokazania propozycji nie przekracza 5 sekund w co najmniej 90% prób. | 50 pomiarów w tym samym środowisku; raportować każdy wynik, medianę i odsetek prób mieszczących się w progu. |
| AK-07 | JAK-06 | Po odmowie dostępu do mikrofonu, błędzie nagrania lub niedostępności usługi użytkownik otrzymuje komunikat, a partia pozostaje w poprawnym stanie. | Testy systemowe, Scenariusze błędów; zrzuty/odpowiedzi i kontrola stanu gry. |
| AK-08 | JAK-07 | Po ponownym odczycie zapisanej partii liczba i kolejność ruchów oraz pozycja końcowa są zgodne ze stanem sprzed odczytu. | Wykonać 5 ruchów, ponownie pobrać partię i porównać historię oraz FEN. |
| AK-09 | JAK-08 | Wszystkie wymagane kontenery uruchamiają się poleceniem podanym w instrukcji, a interfejs jest osiągalny pod wskazanym adresem. | Czyste uruchomienie środowiska testowego; odnotować użyte polecenie, wynik uruchomienia każdego kontenera i wynik żądania HTTP do interfejsu. |

### 3.1. Reguły uznania projektu za zaakceptowany

Projekt można uznać za spełniający przyjęte kryteria, jeżeli:

- kryteria o priorytecie wysokim uzyskają wynik pozytywny;
- dla każdego kryterium zostanie zachowany dowód: wynik testu, pomiar, zrzut lub opis obserwacji;
- niespełnione kryteria zostaną jawnie wskazane wraz z wpływem na jakość i propozycją dalszego działania;
- testy zostaną wykonane w opisanym środowisku, a ograniczenia wyników zostaną odnotowane.

**Progi i wyjątki:** Dla JAK-05 obowiązuje próg z AK-06: 50 prób, z których co najmniej 90% ma zakończyć się w czasie do 5 sekund. Wynik należy podać wraz z konfiguracją i wszystkimi pomiarami; Lighthouse nie zastępuje tego testu. Kryteria wysokiego priorytetu muszą być spełnione, aby uznać projekt za zaakceptowany. Niezaliczone albo nieprzetestowane kryteria należy wykazać jako odchylenia, a nie traktować jako spełnione. Na dzień sporządzenia wyników JAK-09 nie jest spełnione z powodu wykrytego braku kontroli dostępu przy usuwaniu partii.

## 4. Rejestr ryzyk

W projekcie najważniejsze ryzyka dotyczą rozpoznawania mowy, poprawności logiki ruchów oraz niezawodności usług wspierających grę. Poniższa tabela uwzględnia główne zagrożenia dla jakości działania systemu VChess w środowisku lokalnym.

| ID | Ryzyko | Prawdopodobieństwo (1–5) | Skutek (1–5) | Priorytet | Postępowanie / działanie zapobiegawcze |
|---|---|---:|---:|---:|---|
| R-01 | Błędne rozpoznanie polecenia głosowego lub zniekształcenie tekstu po transkrypcji | 4 | 4 | 16 | Przygotować zestaw testowych nagrań, sprawdzać komunikaty o błędnym dopasowaniu i wymuszać potwierdzenie ruchu; dodać walidację niejednoznacznych komend oraz dodatkowe testy dla hałasu i akcentu. |
| R-02 | Niejednoznaczne polecenie lub brak legalnego ruchu dla danej pozycji | 3 | 5 | 15 | Wykorzystywać parser z kontekstem szachowym, odrzucać ruchy bez jednoznacznego dopasowania i wyświetlać czytelne komunikaty; doprecyzować słownik komend i słów kluczowych. |
| R-03 | Niedostępność lub awaria usługi Vosk / Stockfish / Firebase | 2 | 5 | 10 | Zaimplementować obsługę błędów po stronie frontendu i backendu, blokować wykonanie ruchu bez potwierdzenia oraz rejestrować status usługi; w razie awarii wyświetlać komunikat użytkownikowi i nie zmieniać stanu partii. |
| R-04 | Utrata lub niespójność danych partii w bazie Firestore | 2 | 5 | 10 | Zapisować kompletne FEN i historię ruchów, kontrolować kolejność i poprawność danych przy odczycie, wdrażać testy trwałości danych oraz monitorować logi usługi. |
| R-05 | Problemy z uruchomieniem kontenerów Docker lub różnice środowiskowe | 3 | 3 | 9 | Utrzymać instrukcję uruchomienia, walidować środowisko testowe i wersje obrazów, wykorzystywać skrypt uruchamiający i testy wdrożeniowe. |
| R-06 | Słaby mikrofon, szum otoczenia lub różnice akustyczne | 4 | 3 | 12 | Testować w warunkach zbliżonych do użytkowania, rekomendować korzystanie z mikrofonu o dobrej jakości i dodawać informację o jakości nagrania przed przetwarzaniem. |

**Przyjęta skala ocen i progi priorytetu:**

- Prawdopodobieństwo (P): 1 – bardzo małe, 5 – bardzo wysokie.
- Skutek (S): 1 – mały wpływ na działanie, 5 – poważne zagrożenie dla poprawności partii lub bezpieczeństwa użytkowania.
- Priorytet: obliczany jako P × S. Wartości 15 i wyżej uznaje się za ryzyka wysokie, wymagające działań profilaktycznych przed wdrożeniem lub w kolejnej iteracji rozwoju. Ryzyka o priorytecie 10–14 traktowane są jako istotne i wymagają kontroli, a poniżej 10 jako niskie, lecz nadal monitorowane.

## 5. Plan testów

### 5.1. Testy funkcjonalne

Testy funkcjonalne sprawdzają, **co** aplikacja robi: czy realizuje operacje wymagane przez użytkownika i czy zachowuje poprawny stan partii. Poniższe wymagania są zakresem testów, a nie deklaracją, że wszystkie scenariusze zostały już wykonane. Szczegółowe przypadki testowe T-xx znajdują się w tabeli 5.3.

| ID | Wymaganie funkcjonalne | Zakres weryfikacji | Powiązane testy |
|---|---|---|---|
| F1 | Uwierzytelnianie i dostęp do danych | Dostęp do endpointów i danych po uwierzytelnieniu oraz odmowa dostępu bez uprawnień lub dla innego użytkownika. Rejestracja, wylogowanie i ustawienia konta wymagają osobnych scenariuszy, jeśli są częścią ocenianej wersji. | T-11 |
| F2 | Historia partii | Zapis, wyświetlenie, wznowienie i odtworzenie partii; porównanie kolejności ruchów i pozycji. | T-07, T-12 |
| F3 | Tworzenie nowej partii | Utworzenie freeplay i gry z AI; wybór koloru i poziomu trudności; sprawdzenie, czy nowa partia ma poprawny stan początkowy. | T-01, T-05 |
| F4 | Sterowanie głosowe | Nagranie polecenia, rozpoznanie polskiej wypowiedzi i przekazanie tekstu do parsera w kontekście aktualnej pozycji. | T-04 |
| F5 | Walidacja ruchów | Akceptacja legalnego ruchu, odrzucenie ruchu nielegalnego oraz wykrycie polecenia niejednoznacznego. | T-01, T-03 |
| F6 | Potwierdzanie intencji | Wyświetlenie rozpoznanej propozycji; wykonanie dopiero po potwierdzeniu; brak zmiany pozycji i historii po odrzuceniu. | T-01, T-02 |
| F7 | Analiza partii | Analiza pozycji w trybie freeplay, prezentacja wyniku oraz kontrola zachowania dla pozycji zakończonej. | T-05 |

### 5.2. Testy niefunkcjonalne

Testy niefunkcjonalne oceniają **jak** system działa: m.in. czas reakcji, odporność, dostępność, ochronę danych i czytelność interfejsu. Wynik należy podawać wraz z konfiguracją i ograniczeniami pomiaru, gdy są one istotne.

| ID | Wymaganie niefunkcjonalne | Sposób weryfikacji | Powiązane testy |
|---|---|---|---|
| NF1 | Wydajność | Pomiar czasu obsługi polecenia głosowego zgodnie z AK-06 oraz rejestracja czasów odpowiedzi i zasobów w teście obciążeniowym. Lighthouse ocenia ładowanie strony i nie zastępuje tych pomiarów. | T-10, T-14 |
| NF2 | Dostępność i kompatybilność | Uruchomienie na docelowych przeglądarkach i urządzeniach; sprawdzenie obsługi mikrofonu, nawigacji klawiaturą i czytelności elementów. Audyt Lighthouse jest pomocniczym dowodem. | T-08, T-13 |
| NF3 | Bezpieczeństwo | Sprawdzenie uwierzytelnienia, uprawnień do partii innych użytkowników, ochrony danych i konfiguracji komunikacji usług. | T-11, T-15 |
| NF4 | Skalowalność i modularność | Kontrolowane zwiększanie liczby równoległych użytkowników i obserwacja błędów/zasobów; przegląd podziału na usługi i możliwości ich niezależnego uruchomienia. | T-14, T-15 |
| NF5 | Czytelność interfejsu | Test z co najmniej 5 osobami innymi niż autor; obserwacja zrozumienia komunikatów, trudności i odsetka samodzielnie ukończonych zadań. | T-09 |
| NF6 | Dokładność rozpoznawania intencji | Zestaw polskich nagrań z oczekiwaną transkrypcją i ruchem; pomiar poprawności oraz osobne sprawdzenie, że błędne/niejednoznaczne polecenia nie wykonują ruchu. | T-03, T-04, T-06 |

### 5.3. Scenariusze testowe


| ID | Typ | Scenariusz / dane wejściowe | Oczekiwany wynik | Powiązanie |
|---|---|---|---|---|
| T-01 | Funkcjonalny | Wypowiedzenie jednoznacznego legalnego ruchu i jego potwierdzenie. | Ruch zostaje wykonany i widoczny na planszy oraz w historii partii. | AK-01, AK-03 |
| T-02 | Funkcjonalny / negatywny | Odrzucenie zaproponowanego ruchu. | Pozycja i historia partii nie zmieniają się; użytkownik otrzymuje informację o odrzuceniu. | AK-03 |
| T-03 | Funkcjonalny / negatywny | Polecenie niejednoznaczne lub nielegalne. | Użytkownik otrzymuje komunikat o braku dopasowania; ruch nie zostaje wykonany. | AK-04 |
| T-04 | Komponentowy / integracyjny | Podanie rzeczywistego nagrania do uruchomionej usługi Vosk, sprawdzenie zwróconej transkrypcji, a następnie przekazanie tekstu do parsera w kontekście przygotowanej pozycji. | Transkrypcja i zaproponowany ruch są zgodne z oczekiwanym wynikiem; błędna lub niejednoznaczna transkrypcja nie powoduje wykonania ruchu. Test wymaga prawdziwego modelu Vosk i nagrań, nie mocka. | AK-02 |
| T-05 | Integracyjny | Wykonanie ruchu AI i uzyskanie analizy pozycji Stockfish dla określonej pozycji testowej. | Ruch AI jest legalny w pozycji wejściowej, a wynik analizy odpowiada pozycji przekazanej do silnika. | JAK-01 |
| T-06 | Niezawodnościowy | Odmowa dostępu do mikrofonu, błąd nagrania lub niedostępność usługi Vosk. | Błąd jest obsłużony komunikatem, a stan partii pozostaje niezmieniony. | AK-07 |
| T-07 | Trwałość danych | Odczyt zapisanej partii po wykonaniu kilku ruchów. | Odtworzona historia i pozycja są zgodne z zapisanym stanem. | AK-08 |
| T-08 | Wdrożeniowy | Uruchomienie aplikacji według instrukcji Docker. | Kontenery startują poprawnie, a interfejs jest dostępny pod wskazanym adresem. | AK-09 |
| T-09 | Test użyteczności | Co najmniej 5 osób innych niż autor wykonuje ten sam podstawowy scenariusz: rozpoczęcie partii, rozpoznanie ruchu, potwierdzenie i interpretacja komunikatów. Prowadzący nie podpowiada podczas zadania. | Co najmniej 4 z 5 osób samodzielnie kończy scenariusz; dla każdej osoby zapisuje się wykonane zadania, potrzebne podpowiedzi i ocenę zrozumiałości komunikatów. | AK-05 |
| T-10 | Wydajnościowy | Wykonanie 50 pomiarów w tej samej konfiguracji lokalnej, od wysłania nagrania do wyświetlenia propozycji ruchu; użyć stałego zestawu nagrań i zapisać każdy pomiar. | Co najmniej 90% prób kończy się w czasie do 5 s; raport zawiera wyniki, medianę, środowisko i odsetek prób mieszczących się w progu. | AK-06 |
| T-11 | Uwierzytelnianie i autoryzacja | Wywołanie endpointów bez tokenu, z błędnym tokenem oraz z tokenem innego użytkownika; próby odczytu, modyfikacji i usunięcia cudzej partii. | Żądania bez uprawnień są odrzucane, a dane innego użytkownika nie są ujawniane ani zmieniane. | JAK-09 |
| T-12 | Funkcjonalny | Wykonać poddanie partii, a następnie spróbować wykonać kolejny ruch w tej samej partii. | Partia zostaje oznaczona jako zakończona; kolejny ruch jest odrzucony, a pozycja i historia pozostają bez zmian. | JAK-01, JAK-06 |
| T-13 | Kompatybilność i dostępność | Sprawdzić w uzgodnionym środowisku obsługę mikrofonu przy udzielonej i odmówionej zgodzie, podstawową nawigację klawiaturą oraz zachowanie po powiększeniu interfejsu. Test z osobami o ograniczonej sprawności motorycznej jest osobnym badaniem i wymaga udziału takich użytkowników. | Zanotować, czy podstawowe elementy są obsługiwalne, komunikaty o mikrofonie są widoczne, a odmowa zgody nie powoduje błędnej zmiany stanu partii. Nie wyciągać wniosków o dostępności dla grup użytkowników bez przeprowadzenia takiego badania. | JAK-06, JAK-08 |
| T-14 | Współbieżność i obciążenie | W izolowanym środowisku testowym uruchomić równoległe sesje 1, 5 i 10 testowych użytkowników, każdy z własną partią, przez 5 minut na poziom. W trakcie jednej sesji opóźnić odpowiedź AI i zmienić stan partii przed jej odebraniem. Rejestrować czasy odpowiedzi, błędy HTTP oraz CPU/RAM. | Brak pomylenia partii, nielegalnych ruchów i utraty zaakceptowanych zmian. Dla każdego poziomu zapisać liczbę żądań, błędów, czasy odpowiedzi i zasoby; wynik nie stanowi deklaracji docelowej pojemności produkcyjnej. | JAK-01, JAK-05, JAK-06 |
| T-15 | Konfiguracja i odporność usług | W środowisku testowym, pojedynczo, uruchomić scenariusze brakującej/błędnej konfiguracji, niedostępności Vosk, Stockfish i Firebase oraz niekompletnych danych partii. Po każdym scenariuszu przywrócić usługę i ponowić bezpieczną operację. | Aplikacja zwraca jawny błąd zamiast fałszywego sukcesu; stan partii nie zostaje uszkodzony, a po przywróceniu usługi możliwy jest poprawny odczyt lub dalsze działanie. Zapisać scenariusz, komunikat/status, stan przed/po i rezultat odzyskania. | JAK-06, JAK-07, JAK-09 |

**Środowisko testowe:**

Docelowe środowisko testowe odpowiada założeniom projektu: Windows 11, przeglądarka Brave, aplikacja uruchomiona w kontenerach Docker na lokalnym komputerze deweloperskim. Testy API opisane w sekcji 6.1 uruchamiają endpointy FastAPI z parserem i logiką gry, lecz korzystają z pamięciowej atrapy Firestore i nadpisanej zależności uwierzytelnienia. Są testami integracyjnymi w ograniczonym zakresie, a nie pełnym testem integracyjnym wdrożenia ani testem E2E z prawdziwym Firebase, tokenami, przeglądarką i mikrofonem.

**Dane testowe / nagrania:**

Planowany zestaw danych obejmuje komendy głosowe po polsku, legalne i nielegalne ruchy, polecenia niejednoznaczne oraz scenariusze błędów mikrofonu i usługi rozpoznawania mowy. Na moment sporządzenia wyników nie przedstawiono stałego zestawu nagrań z oczekiwaną transkrypcją i ruchem, dlatego nie ma podstaw do oceny skuteczności rzeczywistego komponentu Vosk. Do wykonania T-04 należy nagrać i opisać dane w kontrolowanych warunkach oraz zapisać transkrypcję, wynik parsera i rezultat propozycji dla każdego nagrania.

**Narzędzia:**

- pytest do testów backendowych i jednostkowych,
- przeglądarka Brave do testów interfejsu i scenariuszy użytkownika,
- logi usług Vosk / Stockfish / Firebase do kontroli błędów i stanu aplikacji,
- stoper lub prosty skrypt pomiarowy do pomiaru czasu odpowiedzi,
- zrzuty ekranu i zapis stanu partii (FEN, historia ruchów) jako dowody testów.

## 6. Realizacja i wyniki testów

### 6.1. Testy automatyczne przygotowane w kodzie

Poniższe testy są przykładami sprawdzalnymi automatycznie. Testy API opisane niżej łączą endpointy FastAPI z parserem i logiką szachową, ale używają pamięciowej atrapy bazy oraz zastępują weryfikację tokenu. Nie są więc testem integracji z Firebase ani pełnym E2E.

- **Logika szachowa:** [test_chess_logic.py](./Chess/backend/app/tests/test_chess_logic.py) sprawdza stan początkowy, legalny i nielegalny ruch, mat, roszadę, historię UCI/SAN, bicie w przelocie, promocję piona oraz brak zmiany stanu po błędnym formacie UCI.
- **Parser komend:** [test_parser.py](./Chess/backend/app/tests/test_parser.py) sprawdza normalizację polskich poleceń, rozpoznawanie figur i pól, roszadę, bicie, promocję oraz legalne, nielegalne i niejednoznaczne dopasowanie ruchu.
- **Endpointy usług z atrapami zależności:** [test_vosk_service.py](./Chess/backend/app/tests/test_vosk_service.py) sprawdza obsługę poprawnych i błędnych plików audio oraz błędu rozpoznawania z użyciem atrap. Nie uruchamia rzeczywistego modelu Vosk na nagraniu, więc nie jest testem komponentowym jakości transkrypcji. [test_stockfish_api.py](./Chess/backend/app/tests/test_stockfish_api.py) sprawdza odpowiedzi analizy, mata, niepoprawne FEN i pozycję zakończoną; użycie atrap oznacza, że nie weryfikuje rzeczywistego modelu Stockfish ani połączeń usług.
- **Kontroler frontendu z mockami API/UI:** [main.test.js](./Chess/frontend/src/tests/main.test.js) sprawdza tworzenie i wczytywanie partii, analizę i potwierdzanie ruchu, odrzucenie propozycji oraz zachowanie propozycji po niezrozumiałej odpowiedzi. Nie uruchamia przeglądarki z prawdziwym backendem ani mikrofonu.
- **Testy integracyjne API gry w ograniczonym zakresie:** [test_game_service_integration.py](./Chess/backend/app/tests/test_game_service_integration.py) przechodzi przez utworzenie partii, analizę tekstowej komendy, wykonanie legalnego ruchu i ponowny odczyt stanu. Zawiera 50 przypadków legalnego i 50 nielegalnego ruchu, dla których porównuje odpowiedź oraz pozycję i historię przed i po żądaniu. Sprawdza też odrzucenie nielegalnej komendy, odmowę dla innego identyfikatora użytkownika w testowanym endpointzie oraz poddanie partii i blokadę późniejszego ruchu. Są to testy integrujące endpointy z parserem i logiką, ale używają pamięciowej atrapy Firestore i nadpisują zależność uwierzytelnienia. Nie są pełnym testem integracyjnym: nie weryfikują Firebase, rzeczywistej walidacji tokenu, trwałości po restarcie ani pełnego przepływu przeglądarkowego.

Uruchamianie backendu z katalogu `Chess\backend`:

Zestaw backendowy i raport JUnit XML (100 parametryzowanych przypadków legalnych i nielegalnych ruchów; raport może zawierać wejście, kod i treść odpowiedzi oraz stan FEN/historię przed i po). Pokrycie reguł specjalnych jest również sprawdzane w testach logiki szachowej, ale te przypadki należy odróżniać od 100 testów API:

```powershell
poetry install --with dev --no-root
poetry run python -m pytest -q app/tests --junitxml=ak01-results.xml -o junit_family=legacy
```

Frontend z katalogu `Chess\frontend` (Jest 29, Node.js 14.15+):

```powershell
npm ci
npm test
```

**Wynik testów automatycznych:**
Backend: 143 zaliczone (w tym 104 testy integracyjne API: 50 legalnych i 50 nielegalnych przypadków AK-01 oraz 4 pozostałe scenariusze).
Frontend: 9 zaliczonych w 2 zestawach testów.

### 6.2. Wyniki wykonania

Testy automatyczne uruchomiono na backendzie: Python 3.11.9 / pytest 8.4.2; frontend: Node.js 14.21.3 / Jest 29.7.0. Część testów ręcznych wykonano lokalnie według deklaracji autora; ich zakres i dowody opisano osobno w tabeli. Wynik automatycznych testów API nie oznacza pełnej integracji z Firebase ani zewnętrznymi użytkownikami.

| ID testu | Wynik (Zaliczony / Niezaliczony / Nieprzetestowano) | Dowód / obserwacje | Odchylenia i problemy |
|---|---|---|---|
| T-01 | Zaliczony | Test `test_game_api_parses_command_executes_move_and_returns_updated_state` tworzy partię, analizuje tekst „e cztery”, sprawdza, że propozycja nie zmienia stanu, wykonuje e2e4 i porównuje historię oraz FEN po odczycie. Dodatkowe przypadki API sprawdzają legalne ruchy. Ręczny przepływ głosowy z potwierdzeniem został zadeklarowany, ale nie ma szczegółowego zapisu jego wejścia i wyniku. | Część automatyczna integruje API z parserem i logiką, ale używa atrap bazy i uwierzytelnienia; deklaracja ręczna nie jest niezależnie odtwarzalnym dowodem. |
| T-02 | Zaliczony | Test `main.test.js` potwierdza, że odrzucenie propozycji czyści oczekujący ruch i nie wywołuje `executeMove`. Test API dodatkowo sprawdza niezmienność FEN i historii po samym zaproponowaniu ruchu. | Test UI używa mocków API, a test API nie uruchamia prawdziwego frontendu; nie jest to pełny przepływ E2E. |
| T-03 | Zaliczony | Parametryzowane testy API odrzucają nielegalne ruchy zapisane w formacie UCI i porównują stan przed i po. Osobne przypadki sprawdzają nielegalną komendę i niejednoznaczne dopasowanie. | Przypadki API korzystają z pamięciowej atrapy Firestore. Nie potwierdzają rzeczywistego komunikatu w przeglądarce ani kompletności zaplanowanego zbioru AK-04. |
| T-04 | Niezaliczony | Nie wykonano testu komponentowego rzeczywistego rozpoznawania mowy: brak przebiegu nagrania przez uruchomiony model Vosk oraz porównania rozpoznanej transkrypcji z oczekiwaną. Testy `test_vosk_service.py` używają atrap i sprawdzają obsługę wejścia/błędów, nie jakość działania modelu. | Brak testu komponentu Vosk i stałego zestawu nagrań oznacza, że JAK-02/AK-02 nie są potwierdzone. Do ponownego testu potrzebne są nagrania, oczekiwana transkrypcja i ruch, wynik modelu oraz wynik parsera. |
| T-05 | Zaliczony (deklaracja autora) | Według deklaracji sprawdzono ruch AI i analizę pozycji. Do odtworzenia testu należy zapisać pozycję/FEN wejściowy, tryb i poziom AI, ruch zwrócony przez silnik oraz wynik analizy i sprawdzić legalność ruchu. | Nie przedstawiono konkretnych danych wejściowych ani zapisanych wyników. Testy automatyczne Stockfish używają atrap i nie dowodzą działania rzeczywistej usługi/silnika. |
| T-06 | Zaliczony (deklaracja autora) | Zadeklarowano sprawdzenie obsługi błędów. Opis testu powinien dla każdej próby wskazywać: odmowę mikrofonu, niepoprawny plik lub niedostępność Vosk, komunikat/status i stan FEN/historii przed oraz po. | Brak szczegółowego zapisu nie pozwala potwierdzić, które warianty wykonano. Testy automatyczne z atrapami potwierdzają jedynie wybrane ścieżki obsługi błędów, nie rzeczywistą awarię usługi. |
| T-07 | Częściowo zaliczony | Test API po wykonaniu ruchu odczytuje stan i porównuje FEN oraz historię. Zadeklarowano również ręczny zapis i odczyt partii. | Test automatyczny korzysta z pamięciowej atrapy Firestore; nie sprawdza zapisu do Firebase ani trwałości po restarcie. Ręczna deklaracja nie zawiera wystarczających danych do odtworzenia. |
| T-08 | Częściowo zaliczony | Zadeklarowane zrzuty `docker ps` i strony pod `localhost:8080` oraz odczytowy smoke test wskazują cztery uruchomione kontenery i HTTP 200 dla strony w chwili kontroli. | Potwierdza to dostępność działającego środowiska, nie czyste uruchomienie od zera według instrukcji ani pełną poprawność wszystkich usług. Do odtworzenia należy zapisać polecenie startowe, stan usług i rezultat żądania HTTP. |
| T-09 | Nieprzetestowano | Nie przeprowadzono badania z co najmniej pięcioma osobami innymi niż autor; nie ma obserwacji wykonania zadań ani ocen zrozumiałości komunikatów. | Nie można uznać JAK-04 ani AK-05 za spełnione na podstawie testów autora lub wyniku Lighthouse. |
| T-10 | Nieprzetestowano | Brak 50 pomiarów czasu od wysłania nagrania do pokazania propozycji ruchu. | Lighthouse mierzy głównie ładowanie strony. Jego wynik Performance 97 i FCP/LCP 0,8 s nie są pomiarami rozpoznania mowy i nie zaliczają AK-06. |
| T-11 | Niezaliczony | Test `test_game_endpoints_reject_a_different_user` sprawdza odmowę dla innego użytkownika przy operacji ruchu, lecz nie obejmuje wszystkich endpointów ani rzeczywistej weryfikacji tokenu. Przegląd kodu wykazał, że `POST /game/{game_id}/delete` nie wymaga uwierzytelnienia i nie sprawdza właściciela partii przed usunięciem. | Wykryty defekt: klient mający dostęp do API może usunąć partię, znając jej identyfikator, także gdy należy ona do innego użytkownika. Kod nie został zmieniony w ramach tej korekty dokumentu. JAK-09 pozostaje niespełnione; potrzebny jest test autoryzacji usuwania w izolowanym środowisku. |
| T-12 | Zaliczony | `test_surrender_ends_game_and_rejects_later_moves` sprawdza poddanie partii, stan zakończenia i odrzucenie późniejszego ruchu; porównywane są FEN i historia. | Wynik dotyczy wyłącznie tego scenariusza cyklu życia partii, nie przełączania, wznawiania ani usuwania partii. |
| T-13 | Nieprzetestowano | Nie ma zapisu testu klawiatury, powiększenia interfejsu ani obsługi zgody/odmowy mikrofonu w przeglądarce. Nie przeprowadzono badania z osobami o ograniczonej sprawności motorycznej ani innymi użytkownikami. | Lighthouse Accessibility 88 jest wyłącznie wynikiem automatycznego audytu i nie zastępuje testu ręcznego ani badania z użytkownikami. |
| T-14 | Nieprzetestowano | Nie wykonano kontrolowanego testu współbieżności dla odrębnych kont i partii; brak pomiarów czasów, błędów HTTP oraz CPU/RAM. | Nie ma dowodu zachowania przy wielu użytkownikach ani odporności na równoczesne zmiany stanu. |
| T-15 | Nieprzetestowano | Nie przedstawiono wyników kontrolowanego wyłączania usług, błędnej konfiguracji ani podawania niekompletnych danych i sprawdzenia odzyskania. | Odporność i odzyskiwanie pozostają niezweryfikowane; należy wykonać scenariusze opisane w tabeli 5.3 w izolowanym środowisku. |

**Podsumowanie wyników:** Testy automatyczne backendu (143/143) i frontendu (9/9) zakończyły się pozytywnie dla sprawdzanych przypadków. Testy API obejmują 50 legalnych i 50 nielegalnych ruchów oraz scenariusze parsera i zakończenia partii, ale korzystają z pamięciowej atrapy Firestore i nadpisanej zależności uwierzytelnienia. To integracja endpointów z wybranymi komponentami, a nie pełny test integracyjny ani E2E. T-04 jest niezaliczony, ponieważ nie wykonano testu rzeczywistego komponentu Vosk na nagraniach. T-09, T-10, T-13, T-14 i T-15 pozostają nieprzetestowane; nie przeprowadzono badań z innymi użytkownikami. T-11 jest niezaliczony: wykryto brak uwierzytelnienia i kontroli właściciela w endpointzie usuwania partii, co umożliwia usunięcie cudzej partii przy znajomości jej identyfikatora. Defekt pozostawiono bez zmian w kodzie i należy go traktować jako nierozwiązane ryzyko wysokiego priorytetu. Lighthouse dostarcza wyłącznie pomocniczej informacji o ładowaniu strony i automatycznym audycie dostępności, nie zalicza T-10 ani T-13.

**Zrzuty lokalnego uruchomienia:** Pierwszy zrzut dokumentuje kontenery widoczne jako uruchomione w Dockerze. Drugi pokazuje interfejs działający pod `localhost:8080`, aktywną partię i historię zawierającą ruch `e4`. Dodatkowo wykonano bezpieczny odczytowy smoke test: `docker ps` wykazał cztery kontenery `Up`, a żądanie `GET http://localhost:8080/` zwróciło HTTP 200. Jest to dowód dostępności strony i stanu kontenerów, nie niezależny dowód poprawnego rozpoznania mowy ani zapisu/odczytu z Firebase.

![Kontenery aplikacji widoczne jako uruchomione w Dockerze](image-4.png)

![Interfejs VChess działający lokalnie z aktywną partią](image-5.png)

### 6.3. Audyt Lighthouse

Audyt wykonano dla lokalnej aplikacji dostępnej pod `http://localhost:8080/`. Na załączonym zrzucie widoczne są wyniki: **Performance 97**, **Accessibility 88**, **Best Practices 100** i **SEO 83**. Wśród pokazanych metryk First Contentful Paint i Largest Contentful Paint wynoszą po **0,8 s**.

Wyniki są migawką pojedynczego audytu w lokalnym środowisku, a nie gwarancją wydajności w innych urządzeniach lub sieciach. Lighthouse ostrzegł, że dane IndexedDB mogą wpływać na wynik i zasugerował powtórzenie audytu w oknie incognito. Wynik dostępności 88 wskazuje obszar do dalszej kontroli, ale sam w sobie nie dowodzi zgodności z wymaganiami dostępności ani nie zastępuje testu z użytkownikami. Lighthouse nie mierzy również pełnego czasu rozpoznania mowy i zaproponowania ruchu, więc nie wystarcza do zaliczenia T-10.

![Wyniki audytu Lighthouse lokalnej aplikacji](image-3.png)

## 7. Wnioski

### 7.1. Ocena spełnienia wymagań

Wyniki pokazują, że przygotowane testy automatyczne backendu (143/143) i frontendu (9/9) przechodzą. Potwierdzają one wybrane zachowania logiki szachowej, parsera, endpointów usług i kontrolera UI. Testy API łączą endpointy gry z parserem i logiką, ale korzystają z pamięciowej atrapy bazy oraz zastąpionej autoryzacji. Nie są dowodem integracji z Firebase.

| Wymaganie | Ocena na podstawie dostępnych wyników | Uzasadnienie |
|---|---|---|
| JAK-01 - poprawność funkcjonalna | Potwierdzone dla przygotowanego zestawu | 100 scenariuszy API AK-01 (50 legalnych i 50 nielegalnych ruchów) sprawdza status odpowiedzi oraz stan FEN/historii przed i po. Potwierdzenie dotyczy tego zestawu i logiki/API z atrapą bazy, nie pełnej integracji z Firebase ani UI. |
| JAK-02 - rozpoznawanie poleceń | Niezaliczone / niezweryfikowane | T-04 nie obejmuje rzeczywistego modelu Vosk ani stałego zestawu nagrań; testy z mockami nie potwierdzają skuteczności komponentu. |
| JAK-03 - potwierdzanie i bezpieczne wykonanie | Częściowo potwierdzone | Test frontendu sprawdza odrzucenie bez wywołania wykonania, a testy API weryfikują legalność ruchu. Brakuje dowodów pełnego przepływu UI–backend–baza. |
| JAK-04 - użyteczność | Nieprzetestowane | T-09 nie wykonano z co najmniej pięcioma osobami innymi niż autor; wynik Lighthouse 88 nie zastępuje testu użyteczności. |
| JAK-05 - wydajność | Nieprzetestowane dla poleceń głosowych | Nie wykonano 50 pomiarów czasu od wysłania nagrania do propozycji ruchu. Lighthouse mierzy ładowanie strony i nie zalicza AK-06. |
| JAK-06 - niezawodność | Częściowo potwierdzone | Testy sprawdzają błędy formatu audio i mocka Vosk. Nie ma udokumentowanego testu rzeczywistej awarii usług i niezmienności danych w pełnym wdrożeniu. |
| JAK-07 - trwałość danych | Częściowo potwierdzone | Test API odczytuje zaktualizowany stan z pamięciowej atrapy. Ręczny test zapisu i odczytu zadeklarowano, ale nie ma dowodu pracy z Firebase ani po restarcie usług. |
| JAK-08 - kompatybilność i wdrażalność | Częściowo potwierdzone | Autor deklaruje lokalne uruchomienie, a zrzut Lighthouse pokazuje działającą stronę pod lokalnym adresem. Brakuje zapisu czystego uruchomienia Docker i zakresu przetestowanych przeglądarek/urządzeń. |
| JAK-09 - bezpieczeństwo dostępu | Niespełnione dla usuwania partii; pozostałe ścieżki wymagają dalszej weryfikacji | Test API z nadpisaną zależnością użytkownika sprawdza odmowę dla innego użytkownika w wybranym endpointzie, ale nie weryfikuje prawdziwych tokenów. Endpoint usuwania nie wymaga uwierzytelnienia ani nie sprawdza właściciela partii; jest to wykryty, nierozwiązany defekt. |

W tabeli 6.2 wyniki prób zadeklarowanych przez autora są odróżnione od potwierdzeń wynikających z testów automatycznych. Brak szczegółowych zapisów ogranicza możliwość niezależnego odtworzenia części prób. Oceny „częściowo potwierdzone” nie oznaczają spełnienia wszystkich progów akceptacyjnych.

### 7.2. Najważniejsze ryzyka i ograniczenia

- Brak szczegółowych zapisów wejść, wyników i stanów partii dla części ręcznych prób utrudnia ich niezależne odtworzenie. Opis wyników w tym dokumencie pozostaje tekstowy; dostępne wcześniej zrzuty potwierdzają wyłącznie stan kontenerów i widok aplikacji.
- Testy API nie korzystają z Firebase ani prawdziwej weryfikacji tokenów, więc nie dowodzą trwałości danych ani pełnej ochrony dostępu.
- T-04 nie wykonał testu rzeczywistego komponentu Vosk; brak stałego zestawu nagrań uniemożliwia ocenę jakości rozpoznawania poleceń.
- Endpoint usuwania partii nie sprawdza uwierzytelnienia ani właściciela. Defekt pozostaje nierozwiązany i powoduje niespełnienie JAK-09.
- Nie przeprowadzono badania z innymi użytkownikami (T-09/T-13), testu czasu przetwarzania nagrań (T-10), testu współbieżności (T-14) ani testów odporności usług (T-15).
- Lighthouse wykonano raz lokalnie, a raport zgłosił możliwy wpływ danych IndexedDB. Wynik nie zastępuje pomiarów poleceń głosowych ani badania z użytkownikami.

### 7.3. Proponowane ulepszenia

1. **Uzupełnić tekstowy zapis ręcznych prób**: podać kroki, dane wejściowe, odpowiedzi i FEN/historię przed oraz po. Nie dodano nowych zrzutów ani osobnych plików z dowodami.
2. **Wykonać testy z Firebase Emulator**: sprawdzić zapis/odczyt partii, zachowanie po restarcie i dostęp między testowymi użytkownikami.
3. **Przeprowadzić T-04 na rzeczywistym modelu Vosk** ze stałym zestawem nagrań; zapisać oczekiwany tekst/ruch, wynik transkrypcji i rezultat parsera.
4. **Wykonać T-10 według ujednoliconego AK-06**: 50 pomiarów, próg 90% w czasie do 5 s. Lighthouse raportować osobno jako audyt ładowania strony.
5. **Zorganizować testy z użytkownikami i obciążeniowe**: T-09 z co najmniej pięcioma osobami innymi niż autor; T-13 z właściwymi użytkownikami; T-14 w izolowanym środowisku testowym z osobnymi kontami i partiami.
6. **Naprawa defektu dostępu pozostaje konieczna przed uznaniem JAK-09 za spełnione**: dodać weryfikację uwierzytelnienia i właściciela dla usuwania partii, a następnie przetestować scenariusze właściciela, innego użytkownika i braku tokenu. Kod celowo nie został zmieniony w ramach aktualizacji dokumentu.