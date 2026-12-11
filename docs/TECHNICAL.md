# Analiza techniczna

## Water Fix

Przy wysokich i średnich ustawieniach woda była fioletowa. Analiza zasobów i kodu wykazała różne warianty materiałów zależne od poziomu grafiki. W testowanych pakietach brakowało prawidłowych odwołań do shaderów części materiałów; wariant Light był dostępny. Jest to przesłanka do diagnozy, a nie pełny dowód przyczyny błędu kompilacji shaderów.

`MaterialProvider.ResolveMaterial()` pobiera materiał przez `PlatformSpecificMultiMaterial.GetMaterial(GetMaterialType())`. `MaterialProvider.GetMaterialType()` korzysta z `PlatformFeatures.GetWaterMaterialType()`. Właściwa wartość enum to `SwitchSimple = 2` (Light).

Modyfikacja dla oryginalnej biblioteki o wskazanym SHA-256:

- Metoda `PlatformFeatures.GetWaterMaterialType`, token `0x060037E1`.
- Początek instrukcji IL w pliku: `0x0011450E`.
- Przed: `28 D0 37 00 06 6F CD 37 00 06 2A`.
- Po: `18 00 00 00 00 00 00 00 00 00 2A`.
- Różni się 8 bajtów; rozmiar DLL bez zmian.

Odpowiednik zachowania w C# (pseudokod):

```csharp
public static PlatformSpecificMaterialType GetWaterMaterialType()
{
    return PlatformSpecificMaterialType.SwitchSimple;
}
```

To obejście wykorzystujące istniejący materiał wody, nie naprawa samego uszkodzonego shadera. Inne ustawienia grafiki nie są wymuszane przez tę zmianę.

## Zgodnosc z QuickSave

Generator sprawdza dokladny SHA-256 wejscia, a offset i SHA-256 wyjscia dobiera z tabeli. Dla v2 naglowki PE zostaly rozszerzone, wiec offset jest inny. Polaczenie obu poprawek odtwarza poprzedni testowany plik bit w bit.
