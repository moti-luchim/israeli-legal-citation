# Examples

Every case number and party name below is fictitious and shows syntax only.

## Building

| Details | Command | Result |
| --- | --- | --- |
| civil appeal 1234/20, published 15.3.2021 | `case --kind civil --number 1234 --year 20 --a פלוני --b אלמוני --published 15.3.2021` | ע״א 1234/20 פלוני נ׳ אלמוני (פורסם בנבו, 15.3.2021). |
| criminal appeal 5678/18 | `case --kind criminal --number 5678 --year 18 --a "מדינת ישראל" --b כהן` | ע״פ 5678/18 מדינת ישראל נ׳ כהן. |
| leave to appeal 4321/19 | `case --kind leave --number 4321 --year 19 --a לוי --b ישראלי` | רע״א 4321/19 לוי נ׳ ישראלי. |
| High Court of Justice 9876/21 | `case --kind hcj --number 9876 --year 21 --a פלוני --b הכנסת` | בג״ץ 9876/21 פלוני נ׳ הכנסת. |
| statute section | `statute --section 14 --law "חוק החוזים (חלק כללי)" --hebrew-year התשל״ג --year 1973` | סעיף 14 לחוק החוזים (חלק כללי), התשל״ג-1973. |
| regulation | `regulation --number 3 --name "תקנות סדר הדין האזרחי" --hebrew-year התשמ״ד --year 1984` | תקנה 3 לתקנות סדר הדין האזרחי, התשמ״ד-1984. |

## Checking

Input: `ע"א 1234/2020 פלוני נ' אלמוני`

```
error: straight double quote found - use gershayim (״)
error: straight apostrophe found - use geresh (׳)
warning: the case year should be two digits
warning: citations close with a full stop
warning: no publication note - verify the authority before relying on it
```

Input: `ע״א 1234/20 פלוני נ׳ אלמוני (פורסם בנבו, 15.3.2021).`

```
ok: no structural problems found
```
