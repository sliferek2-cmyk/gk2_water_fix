# gk2_water_fix

Nieoficjalna poprawka fioletowej wody i wodospadów w Graveyard Keeper 2, GOG **1.013.6.4038afd58a**. Wymusza materiał `SwitchSimple` (Light) tylko dla wody. Użytkownik potwierdził działanie oryginalnego wariantu Water Fix.

## Instalacja i aktualizacja z katalogu `mody` (zalecana)

1. Zamknij grę i GOG Galaxy. Zabezpiecz grę oraz zapisy, np. narzędziem [gk2_backupzip](https://github.com/sliferek2-cmyk/gk2_backupzip).
2. W katalogu gry, obok `GraveyardKeeper2.exe`, utwórz folder `mody`.
3. Pobierz [ZIP z repozytorium](https://github.com/sliferek2-cmyk/gk2_water_fix/archive/refs/heads/main.zip) i wypakuj cały folder do `mody`.
4. Uruchom `Zbuduj-i-zainstaluj.cmd` (wymagany Python 3.8+). Katalog gry jest wykrywany automatycznie z położenia instalatora, bez okna wyboru i bez przeszukiwania dysków.
5. Sprawdź wyświetlony wariant i potwierdź `TAK` dopiero po wykonaniu backupu. Instalator wywołuje dotychczasowy generator `build.py`, sprawdza jego wynik i kopiuje zweryfikowany DLL do `Managed`.

```text
Graveyard Keeper 2/
├── GraveyardKeeper2.exe
├── GraveyardKeeper2_Data/
└── mody/
    └── gk2_water_fix-main/
        ├── Zbuduj-i-zainstaluj.cmd
        ├── install.py
        └── build.py
```

Przy następnej aktualizacji wypakuj nowy ZIP do `mody` i uruchom jego własny instalator. Jeśli projekt jest poza katalogiem gry, możesz przeciągnąć folder gry na plik CMD lub przekazać jego ścieżkę jako argument.

**Zabezpieczenia:** skrypt obsługuje wyłącznie rozpoznane SHA-256 kompilacji opisanej w tym repozytorium. Zachowuje bieżący DLL i plik wejściowy w `mody/_kopie_dll/<SHA-256>/Assembly-CSharp.dll`, bez nadpisywania wcześniejszych kopii. Jeśli potrzebny jest oryginał, szuka go także w `Managed/Assembly-CSharp.dll.original`, `Managed/Assembly-CSharp.original.dll` i `input/Assembly-CSharp.dll`. Gdy go nie ma, instalacja zostaje przerwana. Kopie DLL nie zastępują backupu całej gry i zapisów.

Jeżeli QuickSave jest już zainstalowany, instalator dobiera obsługiwany wariant połączony na podstawie SHA-256. Jeżeli Water Fix jest już obecny, niczego nie podmienia.

Dotychczasowe budowanie ręczne poniżej nadal działa. Nowy instalator wymaga testu na Windows; nie zmieniono generatora ani logiki poprawek.

## Budowanie (Python 3)

Zachowaj kopię oryginalnej biblioteki i zapisów gry. Zamknij grę oraz GOG Galaxy. W katalogu repozytorium:

```powershell
python build.py "D:\GOG Games\Graveyard Keeper 2\GraveyardKeeper2_Data\Managed\Assembly-CSharp.dll.original"
```

Wskaż rzeczywistą ścieżkę do niezmodyfikowanej kopii DLL. Generator odrzuca obce wersje i nie nadpisuje plików. Wynik: `build/Assembly-CSharp.dll`. Po utworzeniu kopii zapasowej podmień bibliotekę w folderze `Managed`. Cofnięcie zmiany: przywróć oryginał. Po aktualizacji nie używaj starego DLL.

## Obie poprawki jednocześnie

Najpierw zbuduj samodzielny QuickSave v2 w osobnym projekcie `gk2_quicksave` z oryginalnego DLL. Następnie w `gk2_water_fix` uruchom:

```powershell
python build.py "..\gk2_quicksave\build\v2\Assembly-CSharp.dll" --out "build\combined\Assembly-CSharp.dll"
```

Wynik jest identyczny bitowo z poprzednim połączonym QuickSave v2 + Water Fix. Zainstaluj tylko połączony wynik, nie podmieniaj DLL kolejno dwoma niezależnymi wynikami. Nie ma potrzeby kopiowania oryginalnych bibliotek gry do GitHub. Nie modyfikujemy samych shaderów; materiał wody jest uproszczony.

Szczegóły: [analiza](docs/TECHNICAL.md), [SHA-256](docs/SHA256.md).
