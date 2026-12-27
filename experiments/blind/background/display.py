"""Read-only, self-contained view of the last committed checkpoint."""

import datetime as dt
from collections import Counter
from functools import cache
from html import escape
from string import Template


@cache
def _references():
    from experiments.surfaces.verify import MODELS, load, verify

    return {
        name: verify(load(MODELS / (name + ".json")))
        for name in ("mizhaev", "rost-vigh")
    }


def type_counts(report):
    """Compare every committed embedding, including multiple hits on one trial."""
    from experiments.blind.identify import eight_matches

    counts = Counter()
    for hit in report["hits"]:
        matches = [
            name for name, ref in _references().items() if eight_matches(hit["faces"], ref)
        ]
        if len(matches) > 1:
            raise ValueError("ambiguous reference match")
        counts[matches[0] if matches else "other"] += 1
    return counts


def add_types(totals, report, log):
    """Reporting failures must never invalidate a committed search block."""
    try:
        counts = type_counts(report)
    except Exception as exc:
        log(f"Type comparison failed at {report['start']}: {exc}")
        counts = {"unclassified": len(report["hits"])}
    for key, n in counts.items():
        totals[key] = totals.get(key, 0) + n


def num(n, digits=0):
    return f"{n:,.{digits}f}".replace(",", " ").replace(".", ",")


def duration(seconds):
    if seconds < 60:
        return f"{max(1, round(seconds))} с"
    h, m = divmod(round(seconds / 60), 60)
    if h >= 48:
        return f"{h // 24} дн. {h % 24} ч"
    return f"{h} ч {m:02} мин" if h else f"{m} мин"


LABEL = {
    "starting": "Запуск",
    "running": "В работе",
    "paused": "На паузе",
    "retry": "Повторный запуск",
    "error": "Ошибка",
    "complete": "Завершено",
}


def breakdown(p):
    labels = {"mizhaev": "Мижаев V2", "rost-vigh": "Röst–Vígh", "other": "Без совпадения"}
    total = p["hits"]
    counts = p.get("byType", {})
    pending = total - sum(counts.get(key, 0) for key in labels)
    if pending:
        labels["unclassified"] = "Не проверено"
    parts, rows = [], []
    for key, label in labels.items():
        count = pending if key == "unclassified" else counts.get(key, 0)
        share = 100 * count / total if total else 0
        if count:
            parts.append(f'<i class="{key}" style="width:{share:.6f}%"></i>')
        pct = num(share, 1) + " %" if total else "—"
        rows.append(
            f'<li class="{key}"><span>{label}</span><b>{num(count)}</b><small>{pct}</small></li>'
        )
    note = ""
    if counts.get("other"):
        note += '<p class="muted">Склейки без совпадения с двумя эталонами требуют отдельной проверки.</p>'
    if pending:
        note += '<p class="detail">Для части моделей тип пока не определён. См. журнал запуска.</p>'
    return (
        '<div class="type-bar" aria-hidden="true">' + "".join(parts) + "</div>"
        '<ul class="types" aria-label="Доли от всех найденных моделей">' + "".join(rows) + "</ul>"
        + note
    )


def render(p):
    phase, updated = p["phase"], dt.datetime.fromisoformat(p["updated"])
    n, goal = p["done"], p["goal"]
    rate = p.get("recentRate") or 0
    active = phase in ("starting", "running", "retry")
    device = escape(str(p.get("device") or "GPU").removeprefix("NVIDIA GeForce "))
    detail = escape(str(p.get("detail") or ""))
    eta, finish = "—", "После оценки скорости"
    if n >= goal:
        eta, finish = "Готово", "Все блоки сохранены"
    elif phase == "running" and rate > 0:
        seconds = (goal - n) / rate
        eta = duration(seconds)
        finish = "Около " + (updated + dt.timedelta(seconds=seconds)).strftime("%H:%M · %d.%m.%Y")
    elif phase != "running":
        finish = "Расчёт приостановлен" if phase in ("error", "paused") else "После запуска"
    genus = " · ".join(
        f"Род {escape(str(g))} — {num(v)}"
        for g, v in sorted(p.get("byGenus", {}).items(), key=lambda item: int(item[0]))
    )
    return PAGE.substitute(
        phase=phase,
        label=LABEL[phase],
        active=str(active).lower(),
        updated=int(updated.timestamp() * 1000),
        stamp=updated.strftime("%d.%m.%Y · %H:%M:%S"),
        detail=f'<p class="detail">{detail}</p>' if detail else "",
        device=device,
        n=num(n),
        goal=num(goal),
        pct=num(n / goal * 100, 3),
        pctraw=f"{n / goal * 100:.6f}",
        left=num(goal - n),
        rate=num(rate) if rate > 0 else "—",
        eta=eta,
        finish=finish,
        blocks=num(p["blocks"]),
        found=num(p["found"]),
        hits=num(p["hits"]),
        degenerate=num(p["degenerate"]),
        empty=num(p["empty"]),
        genus=f'<span class="genus">{genus}</span>' if genus else "",
        breakdown=breakdown(p),
        seed=p["seed"],
        first=num(p["first"]),
        last=num(p["first"] + goal - 1),
        retries=num(p.get("retries", 0)),
    )


PAGE = Template("""<!doctype html>
<html lang="ru"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="refresh" content="15">
<title>$pct% · $label · 8 плоскостей</title>
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%23133344'/%3E%3Cpath d='M5 25L16 6L27 25ZM5 25L19 17L27 25M19 17L16 6' stroke='%2370ddcc' stroke-width='2' fill='none'/%3E%3Ccircle cx='19' cy='17' r='3' fill='%23ffcb79'/%3E%3C/svg%3E">
<style>
*{box-sizing:border-box}body{margin:0;color:#142f40;background:#f3f7f6;font:15px/1.5 "Segoe UI",Arial,sans-serif;font-variant-numeric:tabular-nums}main{max-width:910px;margin:auto;padding:clamp(18px,4vw,36px) 18px}
header,.row,nav{display:flex;align-items:center;justify-content:space-between;gap:8px 18px;flex-wrap:wrap}
.tag{color:#08685f;font-size:12px;letter-spacing:1.55px;font-weight:700}
h1{font:600 clamp(26px,4vw,36px)/1.16 Georgia,serif;margin:8px 0}
h2{font-size:18px;margin:0}p,.muted,small{color:#506877}p{margin:10px 0}
small,footer,nav{font-size:14px}article{padding:clamp(16px,3vw,26px);border:1px solid #d5e2e0;border-radius:17px;background:#fff;margin:18px 0 16px}
.status{background:#e5efff;color:#1555b0;border-radius:8px;padding:5px 11px;font-size:14px;font-weight:650}
.status:before{content:"";display:inline-block;background:currentColor;width:8px;height:8px;border-radius:50%;margin-right:7px;vertical-align:1px}
.paused .status{color:#475f72;background:#e6edef}.complete .status{background:#dcf7ee;color:#006b50}
.retry .status,.stale .status{background:#ffefd7;color:#8a4500}.error .status{background:#ffebe7;color:#ac3522}
.detail,#warn{font-size:14px;overflow-wrap:anywhere;white-space:pre-wrap;padding:9px 13px;border-radius:7px;background:#e7efef;color:#304c59}
#warn,.error .detail{background:#fff1df;color:#8c390b}
.amount{margin-top:16px;align-items:baseline}.amount b{font-size:clamp(23px,3vw,29px);font-weight:650}
.pct{font-size:20px;font-weight:650;color:#1759be}
.rail{margin:9px 0 18px;border-radius:8px;background:#e5edef;overflow:hidden;height:10px;display:flex}
.rail i{width:$pctraw%;background:#2866cd;display:block}.complete .rail i{background:#098768}
.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:15px 20px}
.grid span{color:#4b6677;font-size:14px}.grid b{display:block;color:#193746;font-weight:650;font-size:clamp(19px,2.7vw,23px)}
.grid em{font-size:13px;font-style:normal;display:block}.results{grid-template-columns:repeat(4,minmax(0,1fr));margin-top:13px}
.results span:first-child b,.genus{color:#006e5b}.genus{font-weight:600;font-size:14px}
.types-head{border-top:1px solid #e1ecea;margin-top:15px;padding-top:12px}
.types-head h3{margin:0;font-size:15px;font-weight:650}
.mizhaev{--ink:#087e70}.rost-vigh{--ink:#7451bd}.other{--ink:#b25b0b}.unclassified{--ink:#647688}
.type-bar{display:flex;gap:2px;height:7px;overflow:hidden;border-radius:6px;background:#e6eeed;margin:9px 0}
.type-bar i,.types span:before{background:var(--ink)}
.types{list-style:none;padding:0;margin:0;display:flex;flex-wrap:wrap;justify-content:space-between;gap:6px 16px}
.types li{display:flex;gap:8px;align-items:baseline;font-size:14px}
.types span:before{content:"";display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:7px}
.types b{font-size:17px;font-weight:650}.types small{font-size:13px}
@media(max-width:740px){.types{display:grid;gap:3px;grid-template-columns:1fr}.types li{display:grid;grid-template-columns:1fr auto 65px}.types small{text-align:right}}
section{margin-top:20px;padding:17px 0 0;border-top:1px solid #deebe8}
.meta{margin-top:17px;font-size:13px;color:#516878}.muted{font-size:14px}
a{color:#095e64;text-underline-offset:3px}nav{justify-content:flex-start;margin-top:16px}
code{font-size:13px;background:#e3eceb;color:#294c55;border-radius:4px;padding:2px 5px}
@media(max-width:680px){.results{grid-template-columns:repeat(2,minmax(0,1fr))}.amount b{font-size:22px}.grid{gap:15px 10px}.forecast{grid-template-columns:repeat(2,minmax(0,1fr))}.forecast span:last-child{grid-column:span 2}.forecast span:last-child b,.forecast span:last-child em{display:inline-block;margin-left:10px}main{padding:20px 12px}.row.amount{gap:1px 14px}}
@media(max-width:400px){.grid b{font-size:17px}.grid span{font-size:13px}.grid em{font-size:12px}.amount b{font-size:20px}.amount{font-size:14px}.pct{font-size:17px}.forecast span:last-child em{display:block;margin:0}}
</style></head>
<body class="$phase"><main>
<header><span class="tag">СИЛАШШИ · 06.2</span><small>Обновлено $stamp</small></header>
<h1>Миллиард наборов восьми плоскостей</h1>
<div class="muted">Случайный поиск без заданной склейки · Любое число ручек</div>
<article>
<div class="row"><h2>$device · Проверка на CPU</h2><span class="status" id="status">$label</span></div>
<p id="warn" hidden>Обновлений нет больше трёх минут. Показаны последние сохранённые результаты. Проверьте журнал запуска.</p>$detail
<div class="row amount"><span><b>$n</b> <span class="muted">из $goal</span></span><span class="pct">$pct%</span></div>
<div class="rail" role="progressbar" aria-label="Выполнено" aria-valuenow="$pctraw" aria-valuemin="0" aria-valuemax="100"><i></i></div>
<div class="grid forecast">
<span>Скорость, попыток/с<b>$rate</b><em>По последним блокам</em></span>
<span>Осталось времени<b id="eta">$eta</b><em id="finish">$finish</em></span>
<span>Осталось попыток<b>$left</b><em>Сохранено блоков — $blocks</em></span>
</div>
<section><h2>Проверенные результаты</h2>
<div class="grid results">
<span>Найдено моделей<b>$hits</b></span>
<span>Успешных попыток<b>$found</b></span>
<span>Без модели<b>$empty</b></span>
<span>Вырождений<b>$degenerate</b></span>
</div>
<div class="row types-head"><h3>Типы склейки</h3>$genus</div>
$breakdown</section>
<div class="meta">Seed $seed · № $first – $last · Повторных запусков — $retries</div>
</article>
<footer>
<p>В счётчики входят первые 10 000 000 попыток из предыдущей серии и новые сохранённые блоки. Пилотные 10 000 попыток исключены. Каждая найденная модель проходит независимую проверку.</p>
<p>Для паузы после обработки выданных блоков запустите <code>python -B run.py --pause</code> в этой папке. Для продолжения запустите <code>python -B run.py --resume</code>. Страница обновляется каждые 15 секунд. Её можно закрыть.</p>
<nav><a href="progress.json">Счётчики JSON</a><a href="history.log">Журнал запуска</a></nav>
</footer></main>
<script>
function checkAge() {
  if (!$active || Date.now()-$updated <= 180000) return;
  document.body.classList.add("stale");
  document.getElementById("warn").hidden=false;
  document.getElementById("status").textContent="Нет обновлений";
  document.getElementById("eta").textContent="—";
  document.getElementById("finish").textContent="Прогноз устарел";
  document.title="Нет обновлений · 8 плоскостей";
}
checkAge(); setInterval(checkAge,5000);
</script></body></html>""")
