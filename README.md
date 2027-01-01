# israeli-legal-citation

**מחולל ומאמת אזכורים משפטיים ישראליים — מתוך המסמך עצמו.**

Generate and check Israeli legal citations (כללי האזכור האחיד) from inside a document.

הפרויקט נותן לכותבי מסמכים משפטיים בישראל — ולסוכני AI שעובדים איתם — כלים להפיק אזכור נכון לפי כללי האזכור האחיד, ולבדוק אזכורים קיימים במסמך: מבנה, פיסוק עברי, שמות הצדדים, מספר ההליך וציון הפרסום.

## מה יש כאן / What is here

| קובץ | תיאור |
| --- | --- |
| `CITATION-RULES.md` | תמצית כללי האזכור האחיד: מבנה לכל סוג הליך, פורמט חקיקה ותקנות, וכללי פיסוק עבריים |
| `format_citation.py` | כלי שורת פקודה שבונה אזכור תקין ומאמת אזכור קיים (כולל בדיקה עצמית) |
| `SKILL.md` | הוראות לסוכן AI: איך מייצרים אזכור, איך מאמתים, ומתי מסמנים "דורש אימות" |
| `examples.md` | דוגמאות קלט/פלט — כולן פיקטיביות |

## שימוש / Usage

```bash
# אזכור הליך
python3 format_citation.py case --kind civil --number 1234 --year 20 --a פלוני --b אלמוני --published 15.3.2021
# ע״א 1234/20 פלוני נ׳ אלמוני (פורסם בנבו, 15.3.2021)

# אזכור חקיקה
python3 format_citation.py statute --section 14 --law "חוק החוזים (חלק כללי)" --hebrew-year התשל״ג --year 1973
# סעיף 14 לחוק החוזים (חלק כללי), התשל״ג-1973

# בדיקת אזכור קיים
python3 format_citation.py check "ע״א 1234/20 פלוני נ׳ אלמוני (פורסם בנבו, 15.3.2021)"

# בדיקה עצמית של הכלי
python3 format_citation.py selftest
```

## מפת דרכים / Roadmap

- **0.1 (נוכחי):** מחולל אזכורים לכל סוגי ההליכים והחקיקה, מאמת אזכור בודד, בדיקה עצמית.
- **0.2:** סורק מסמך שלם (docx / טקסט) שמאתר מחרוזות אזכור ומחזיר רשימת ממצאים לפי חומרה.
- **0.3:** אימות מול מקור רשמי (נבו / אתר הרשות השופטת) לפני סימון אזכור כתקין.
- **0.4:** הצעות תיקון בתוך המסמך (track changes) במקום רשימה נפרדת.
- **0.5:** מאגר בדיקות עם אזכורים אמיתיים ומאומתים לכל סוג הליך.

## רישיון / License

**גרסה 0.1 (הדמו הקיים):** MIT — ראו `LICENSE`. זכויות שכבר הוענקו לפי רישיון זה אינן משתנות.

### מדיניות רישוי לגרסאות עתידיות / Future releases licensing policy

הגרסה המתקדמת טרם פורסמה. היא מיועדת לשימוש אקדמי ולא־מסחרי בלבד (הוראה, לימוד ומחקר משפטי). כל שימוש מסחרי, שימוש מקצועי בתשלום, שילוב במוצר או בשירות מסחרי, או הפצה מסחרית יחייב אישור מראש ובכתב מאת מתן דהן.

לא יינתן במסגרת הרישיון האקדמי היתר להעתיק או לנצל את המנוע, הקוד, הסקיל, המיפויים, מקרי הבדיקה או הפלטים שלו לצורך אימון, כוונון (fine-tuning), זיקוק, הפקת מערכי אימון או בנייה ושיפור של מודלים ומנועים נגזרים, גם אם הפעילות אינה מסחרית. שימוש רגיל בכלי לצורך הפקת אזכורים במסגרת לימודים ומחקר יישאר מותר.

אימות מקוון, ככל שיופץ, יהיה אופציונלי ובכפוף להרשאות ולתנאי השימוש של כל מקור בנפרד. רישיון למנוע אינו מקנה זכויות במקורות צד שלישי.

**English:** The current v0.1 proof of concept remains governed by its MIT license; this notice does not withdraw rights already granted. Future releases of the advanced engine are intended to be source-available for non-commercial academic use only. Commercial or paid professional use, commercial integration and distribution will require prior written permission from Matan Dahan. The academic license will not authorize AI/ML training, fine-tuning, distillation, training-data generation, or creation or improvement of derivative models or engines using the engine, code, skill, mappings, test cases or outputs, even for non-commercial purposes. Ordinary citation generation for academic study and research is intended to remain permitted. Any online verification will be optional and subject to each external provider’s applicable terms and permissions. The final license will accompany the relevant future release.

## הבהרה / Notice

כל מספרי ההליכים והצדדים בדוגמאות פיקטיביים ונועדו להדגים תחביר בלבד. הפרויקט אינו ייעוץ משפטי, וכל אסמכתה חייבת אימות במקור רשמי (נבו, אתר הרשות השופטת, אתר הכנסת) לפני שהיא מוגשת.
Every case number and party name in the examples is fictitious and demonstrates syntax only. This project is not legal advice, and every authority must be verified against an official source before it is relied on.
