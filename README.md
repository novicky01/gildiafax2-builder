# Gildia FAX 2 – NRG Builder

Podgląd 3D z planem każdej warstwy, numerami slotów, trybem „rząd po rzędzie”, lotem kamerą i siatką bloków.
Strona: https://novicky01.github.io/gildiafax2-builder/

## Jak z tego korzystać

- **Lot kamerą:** klawisz `F` (WASD, Spacja w górę, Shift w dół, Ctrl szybciej, kółko zmienia prędkość).
- **Duży plan warstwy:** `P`. **Rząd po rzędzie:** `R` i strzałki ← →. **Numery na planie:** `N`. **Siatka bloków:** `G`.
- **Warstwy:** strzałki ↑ ↓. Postęp (zbudowane warstwy) zapisuje się w przeglądarce.
- **Prawdziwe tekstury:** kliknij u góry „Tekstury z gry” i wskaż plik `1.8.8.jar`
  (`%APPDATA%\.minecraft\versions\1.8.8\1.8.8.jar`) albo resource pack `.zip` w układzie 1.8.
  Tekstury zostają zapamiętane w przeglądarce. Nie ma ich w tym repozytorium, bo należą do Mojang.

## Jak to edytować

- **Podmiana budowli:** wgraj na GitHubie nowy plik `.schematic` (stary format 1.8) pod nazwą `gildiafax2.schematic`
  (Add file → Upload files → Commit). Strona sama się odświeży po 1–2 minutach.
- **Przełącznik budowli:** lista jest w `index.html` w `window.SCHEMS` (nazwa i plik). Przełącza się ją przyciskami u góry strony.
- **Nazwy i kolory bloków:** w `index.html` jest tabela `window.INFO` (id:data → nazwa po polsku i kolor).
- **Cała strona (wygląd, funkcje):** kod jest w `index.html`, a szablon w `narzedzia/nrg_tool.tpl.html`.
  Przebudowa z szablonu: `python narzedzia/zbuduj.py gildiafax2.schematic index.html gildiafax2 gildiafax2.schematic calagildiafax.schematic logokithc.schematic glowy.schematic busio.schematic`.
- Wszystkie bloki są domyślnie widoczne.
