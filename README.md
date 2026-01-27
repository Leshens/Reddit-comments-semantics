## Uruchomienie

Krótka instrukcja uruchomienia projektu lokalnie.

- Utwórz środowisko wirtualne i je aktywuj:

```powershell
python -m venv venv
# PowerShell
.\venv\Scripts\Activate.ps1
# (lub w CMD)
.\venv\Scripts\activate
```

- Zainstaluj zależności:

```powershell
pip install -r requirements.txt
```

- Skonfiguruj dostęp do Reddit (PRAW):

	- W pliku `praw.ini` (w katalogu projektu) uzupełnij dane:

```
[DEFAULT]
client_id=YOUR_CLIENT_ID
client_secret=YOUR_CLIENT_SECRET
user_agent=your_app_name by /u/your_reddit_username
```

- Opcjonalnie ustaw parametry analizy edytując `analyze.py` (na początku pliku):

	- `SUBREDDIT` — nazwa subreddita (np. "politics")
	- `DATE` — data w formacie `YYYY-MM-DD` (np. `2024-07-13`)
	- `TOP_POSTS`, `TOP_COMMENTS` — ile postów/komentarzy analizować

- Uruchom skrypt:

```powershell
python analyze.py
```

- Wyniki i wygenerowane pliki znajdziesz w katalogu `docs/`:

	- `docs/index.html` — strona z tabelą wyników
	- `docs/emotions.png` — wykres rozkładu emocji (jeśli wygenerowano)

Uwaga: model Hugging Face zostanie pobrany przy pierwszym uruchomieniu (wymagane połączenie internetowe). Skrypt korzysta z PRAW i wymaga poprawnie skonfigurowanego `praw.ini`.

## Cel:
Celem jest stworzenie aplikacji do analizy semantycznej wpisów na portalu społecznościowym, Reddit. Ma to na celu pokazanie aktualnie panujących emocji na dany temat pośród internautów. 
## Udziałowcy
|            | Karta  Udziałowca                              |
|----------------|--------------------------------------------|
| Karta          | Udziałowca                                 |
| Identyfikator  | UOB1                                       |
| Nazwa          | Zespół projektowy                          |
| Opis           | Student realizujący projekt                |
| Typ            | Ożywiony bezpośredni                       |
| Punkt widzenia | Perspektywa zespołu wykonawczego systemu   |
| Ograniczenia   | Czas                                       |

|            | Karta  Udziałowca                              |
|----------------|--------------------------------------------|
| Karta          | Udziałowca                                 |
| Identyfikator  | UOP1                                       |
| Nazwa          | Użytkownik                        |
| Opis           | Osoba korzystająca z aplikacji                |
| Typ            | Ożywiony pośredni                       |
| Punkt widzenia | Perspektywa użytkownika systemu   |
| Ograniczenia   | nie posiada uprawnień do ingerowania w aspekty techniczne związane z procesem tworzenia aplikacji |

|            | Karta  Udziałowca |
|----------------|--------------------------------------------|
| Identyfikator  | UNB1                                       |
| Nazwa          | Technologie                         |
| Opis           | Wszystkie technologie wspierające projekt               |
| Typ            | Nieożywiony bezpośredni                       |
| Punkt widzenia | Oprogramowania programistyczne   |
| Ograniczenia   | Dynamicznie rozwijające się technologie|

##Analiza ryzyk
| Kategoria  | Ryzyko                         | Charakterystyka | Prawdopodobieństwo | Wpływ | Planowana reakcja | Planowane działanie |
|------------|----------------|-----------------|--------------------|--------|-------------------|---------------------|
| Dostawcy   | Zależność od dostawców usług   | Jeśli aplikacja jest oparta na zewnętrznym dostawcy oprogramowania lub usług chmurowych, istnieje ryzyko, że dostawca może napotkać problemy finansowe, przestój usług lub zakończyć działalność. | Ś | W | Akceptacja | Wybrać zaufanego dostawcę, przygotować plan na utratę przez niego usługi |
| Jakość     | Błędy w oprogramowaniu         | Istnieje ryzyko wystąpienia błędów w oprogramowaniu, które mogą prowadzić do nieprawidłowego działania aplikacji lub utraty danych. | Ś | W | Unikanie | Wykrywanie błędów oraz kontrola kodu |
| Jakość     | Niedoskonałości w interfejsie użytkownika | Nieprawidłowe zaprojektowanie interfejsu użytkownika może prowadzić do frustracji i zamieszania u użytkowników, co wpływa na ich doświadczenie. | Ś | Ś | Wzmocnienie | Doskonalenie interfejsu na podstawie informacji od użytkowników |
| Prawo      | Brak zgodności z przepisami i regulacjami | Aplikacja musi być zgodna z przepisami, a ich nieprzestrzeganie może prowadzić do kar finansowych, problemów reputacyjnych lub zamknięcia działalności. | N | W | Podjęcie | Poprawa programu w zgodności z przepisami |

## Wymagania
### Wymagannia ogólne
| Identyfikator | Priorytet | Nazwa                              | Opis |
|---------------|-----------|------------------------------------|------|
| BG-01         | Must  | Zgodność z regulacjami ochrony danych | Aplikacja musi być zgodna z obowiązującymi przepisami dotyczącymi ochrony danych osobowych |
| BG-02         | Must  | Zgodność z regulacjami ochrony danych | Aplikacja musi być zgodna z obowiązującymi przepisami dotyczącymi ochrony danych osobowych |
### Wymagania funcjonalne
| Identyfikator | Priorytet | Nazwa                               | Opis | Kryteria |
|---------------|-----------|-------------------------------------|------|----------|
| REQ-01        | Must  | Analiza                             | Semantyczna analiza wpisów na portalu Reddit | Analiza semantyczna wpisów |
| REQ-02        | Must  | Strona internetowa                  | Strona internetowa do wyświetlania wyników analizy | Łatwa w obsłudze; Dobrze wyglądająca |
| REQ-03        | Must  | Generowanie wyników na podstawie analizy | — | Generowanie wyników będących łatwymi w zrozumieniu |
| REQ-04        | Should| Wybór zakresu analizy przez użytkownika | — | Wybór subreddita; Wybór zakresu czasu |
### Wymagania niefukcjonalne
| Identyfikator | Priorytet | Nazwa | Kryteria |
|---------------|-----------|-------|----------|
| NFREQ-1       | Could | Ciemny motyw | Strona posiada ciemny motyw |
| NFREQ-2       | Could | Wymagania UX – 10 heurystyk Nielsena | Spełnienie 10 heurystyk Nielsena |
| NFREQ-3       | Should| Spójne cechy graficznego interfejsu użytkownika | Ładnie wyglądająca strona |
### Wymagania na środowisko docelowe
| Identyfikator | Priorytet | Nazwa | Kryteria |
|---------------|-----------|--------|----------|
| ŚREQ-1        | Must  | Kompatybilność z powszechnymi przeglądarkami | Aplikacja działa bezproblemowo na najpopularniejszych przeglądarkach |

## Narzędzia Deweloperskie
|Technologia|	Opis|
|---|---|
|Python|	język programowania
|RoBERTA|	model do analizy semantycznej
|CoPilot| Asystent AI
|GitHub|	serwis do kontroli versji
|Visual Studio Code| 	IDE

