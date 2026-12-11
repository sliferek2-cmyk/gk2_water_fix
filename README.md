# gk2_water_fix

Nieoficjalna poprawka fioletowej wody i wodospadów w Graveyard Keeper 2, GOG **1.013.6.4038afd58a**. Wymusza materiał `SwitchSimple` (Light) tylko dla wody. Użytkownik potwierdził działanie oryginalnego wariantu Water Fix.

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
