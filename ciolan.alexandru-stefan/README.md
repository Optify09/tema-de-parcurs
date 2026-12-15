# Tema de parcurs 1 - Proiect Python

- **Student:** Ciolan Alexandru-Ștefan
- **Grupa:** 423E
- **Echipa:** E58
- **Seria:** E, prof. Voiculescu
- **GitHub:** https://github.com/Optify09/tema-de-parcurs/tree/ciolan.alexandru-stefan/ciolan.alexandru-stefan

---

## 1. Prerequisites & run

### Ce trebuie instalat

- **Python 3** (testat cu Python 3.14.7), de pe https://www.python.org/downloads/ – la instalare se bifează „Add python.exe to PATH”. Verificare: `python --version`
- **Git** (doar pentru `git clone`), de pe https://git-scm.com/downloads
- Pachetele din `requirements.txt`, cu versiunile fixate: `pandas==3.1.2`, `matplotlib==3.11.2`, `flask==3.1.3`, `pytest==9.2.0`

### Instalare (Windows, PowerShell)

```powershell
git clone -b ciolan.alexandru-stefan https://github.com/Optify09/tema-de-parcurs.git
cd tema-de-parcurs\ciolan.alexandru-stefan
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```
Dacă PowerShell nu permite activarea (`running scripts is disabled`), se rulează o dată `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, apoi se reia activarea.

### Rulare Problema 1

Din folderul `problema1`:
```powershell
python main.py
python -m pytest -v
```
`main.py` afișează:
```
Position:  Dev
Name :  Alin , Salary:  5000
emp_count (Manager): 2
emp_count (Employee): 2
```
Testele trebuie să dea `11 passed`.

### Rulare Problema 2

Din folderul `problema2` (căile `"data.csv"` și `"static/..."` sunt relative la folderul curent; din alt folder apare `FileNotFoundError`):
```powershell
python grafice.py
python app.py
```
- `grafice.py` deschide cele 3 grafice în ferestre matplotlib.
- `app.py` pornește serverul web. Pagina se deschide manual la **http://127.0.0.1:5000**, iar serverul se oprește cu `Ctrl+C`.

---

## 2. Explicație

### Calculul lui X și Y

- **X** = `len("Alexandru-Stefan")` = **16**, deci **X % 6 = 4**
- **Y** = `len("Ciolan")` = **6**

| Valoare | Cerință |
|---|---|
| X % 6 = 4 | `Manager.display_employee` afișează **doar poziția**; ultimul grafic: **oranj și albastru**, marker **punct** |
| X = 16, Y = 6 | graficele cu **primele 16** și **ultimele 6** valori |
| Y / 5 = 1.2 | **1** manager (rotunjit în jos: nu se poate crea o parte dintr-un obiect) |
| Y / 6 = 1 | **1** task pentru fiecare manager |

Departamentul: **`E58_Ciolan`** (numărul echipei și numele de familie, separate cu `_`).

### Problema 1

#### `employee.py` – fișierul primit, cu două corecturi

1. **`empCount` → `emp_count`** (liniile 3, 9, 19): `display_emp_count` (linia 13) folosea `emp_count`, care nu exista, și dădea `AttributeError`. Am păstrat numele din cerință.
2. **`emp1` mutat sub `if __name__ == "__main__":`** (liniile 49-50): la `import`, Python execută tot fișierul, deci `emp1` era creat la fiecare import și creștea `emp_count`. Acum este creat doar la rularea directă a fișierului.

Salariul a rămas `str` (`"5000"`), ca în fișierul primit, pentru că doar se afișează.

#### `manager.py` – clasa Manager

| Linia | Ce face |
|---|---|
| 3 | `class Manager(Employee)`: `Manager` **moștenește** atributele și metodele lui `Employee`. |
| 4 | `mgr_count` – **variabilă de clasă** (`int`), comună tuturor managerilor. |
| 7 | `super().__init__(name, salary)` rulează constructorul din `Employee`, deci managerul este numărat și în `emp_count`. |
| 8 | `self.tasks = task` – taskurile ca **`dict`** `{nume_task: status}`, același atribut folosit de metodele moștenite `modify_task` și `display_task`. |
| 9-10 | Poziția și departamentul (`str`). |
| 11 | `Manager.mgr_count += 1` – prin numele clasei; `mgr_count += 1` simplu ar da `UnboundLocalError`. |
| 13-14 | **Suprascrie** `display_employee`: afișează doar poziția (X % 6 = 4). |
| 16-18 | **Suprascrie** `__del__`: `super().__del__()` scade `emp_count`, apoi se scade `mgr_count`. |

#### `main.py` – programul principal

| Linia | Ce face |
|---|---|
| 4 | `man1` (`Manager`): 1 manager cu 1 task, `{"Code reviewer": "New"}`, poziția `"Dev"`, departamentul `"E58_Ciolan"`. |
| 5 | Afișează doar poziția – se apelează versiunea din `Manager` (**polimorfism**). |
| 6-7 | `emp1` (`Employee`) – afișează numele și salariul. |
| 8-9 | `emp_count` pentru o instanță `Manager` și una `Employee`: ambele afișează **2**, pentru că este o variabilă de clasă comună, iar managerul a fost numărat și ca angajat. |

#### Testele pytest (bonus)

- **`test_employee.py`** (5 teste): afișarea, `display_emp_count`, scăderea contorului la ștergere, salvarea atributelor, `modify_task`.
- **`test_manager.py`** (6 teste): moștenirea, creșterea ambelor contoare, `mgr_count` neschimbat la crearea unui `Employee`, scăderea contoarelor la ștergere, `display_employee` afișează **doar** poziția, salvarea atributelor.

Două idei folosite în teste:
- **`capsys`** (din pytest) capturează textul afișat cu `print`; în el se caută cu `in` / `not in`.
- Contoarele sunt variabile de clasă comune tuturor testelor, așa că fiecare test compară cu **valoarea de dinainte** (+1 / -1), nu cu o valoare fixă. Astfel testele nu depind unele de altele.

### Problema 2

#### `grafice.py` – datele și graficele

| Linia | Ce face |
|---|---|
| 4-5 | `X = 16`, `Y = 6` (`int`), calculate cu `len()`. |
| 7-8 | `read_data()` citește `data.csv` și returnează un **`DataFrame`** (169 de rânduri, 4 coloane). |
| 11 | **Toate valorile**: `df.plot()`; `grafic1` este un **`Axes`** (un grafic matplotlib). |
| 13-14 | **Primele X valori**: `df.head(X)[["Durata", "Puls", "Calorii"]]` – `DataFrame` 16 × 3. |
| 16-17 | **Ultimele Y valori**: `df.tail(Y)[["Durata", "Puls"]]` – `DataFrame` 6 × 2, cu `color=["orange", "blue"]` și `marker="."`. |
| 19 | Returnează cele 3 grafice ca **tuplu** de `Axes`, ca să fie refolosite de aplicația web. |
| 21-24 | Doar la rularea directă: afișează graficele cu `plt.show()`. La importul din `app.py` nu se deschide nicio fereastră. |

`.plot()` doar desenează graficul în memorie, iar `plt.show()` îl afișează. Cele 5 celule goale din coloana Calorii apar ca mici întreruperi pe primul grafic.

#### `app.py` – aplicația web Flask (bonus)

| Linia | Ce face |
|---|---|
| 2-3 | `matplotlib.use("Agg")` – graficele se desenează doar ca imagini, fără ferestre (nepotrivite într-un server web). Trebuie setat înainte de crearea graficelor. |
| 5 | Importă `read_data` și `create_plots` din `grafice.py`. |
| 7 | `app` (`Flask`) – aplicația web. |
| 9-10 | `@app.route("/")` leagă funcția `index()` de pagina principală. |
| 12 | `g1`, `g2`, `g3` (`Axes`) – cele 3 grafice. |
| 13-15 | `get_figure()` returnează figura (`Figure`), iar `savefig` o salvează ca PNG în `static/`. |
| 16 | `plt.close("all")` închide figurile, ca să nu se adune în memorie la fiecare reîncărcare a paginii. |
| 17 | `render_template` completează `templates/index.html` și returnează HTML-ul (`str`). |
| 20 | `app.run(debug=True)` pornește serverul, cu repornire automată la modificarea codului. |

În `templates/index.html`, `{{ url_for('static', filename='grafic1.png') }}` (sintaxă Jinja2) devine adresa imaginii, `/static/grafic1.png`. Imaginile din `static/` sunt incluse în repository, ca folderul să existe pentru `savefig`.

### Git / GitHub (bonus)

- `main` conține doar commit-ul inițial cu `.gitignore`; soluția este pe branch-ul **`ciolan.alexandru-stefan`**, în subfoldere pentru fiecare problemă.
- `.gitignore` exclude `.venv/`, `__pycache__/` și `.pytest_cache/`.

---

## 3. Referințe

Din enunț:
- pandas: https://www.w3schools.com/python/pandas/default.asp
- matplotlib: https://www.w3schools.com/python/matplotlib_intro.asp
- Flask în VS Code: https://code.visualstudio.com/docs/python/tutorial-flask
- Testare în VS Code: https://code.visualstudio.com/docs/python/testing
- pytest: https://www.tutorialspoint.com/pytest/index.htm

Documentație oficială:
- Python, `__main__`: https://docs.python.org/3/library/__main__.html
- pandas, `DataFrame.plot`: https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.plot.html
- matplotlib, backend-uri: https://matplotlib.org/stable/users/explain/figure/backends.html
- Flask, Quickstart: https://flask.palletsprojects.com/en/stable/quickstart/
- pytest, `capsys`: https://docs.pytest.org/en/stable/how-to/capture-stdout-stderr.html

Conversatie AI:
- Claude Code: https://claude.ai/code/cshk_01Tgz1ro3ZzDZ9Us9H88x7ng5QUhPzd1YStuNBsruMNuuH
