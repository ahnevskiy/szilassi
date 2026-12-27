"""Read-only, self-contained view of the last committed checkpoint."""

import datetime as dt
import re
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


def num(n, digits=0, lang="ru"):
    value = f"{n:,.{digits}f}".replace(",", " ")
    return value.replace(".", ",") if lang == "ru" else value


def duration(seconds, lang="ru"):
    sec, minute, hour, day = ("с", "мин", "ч", "дн.") if lang == "ru" else ("s", "min", "h", "d")
    if seconds < 60:
        return f"{max(1, round(seconds))} {sec}"
    h, m = divmod(round(seconds / 60), 60)
    if h >= 48:
        return f"{h // 24} {day} {h % 24} {hour}"
    return f"{h} {hour} {m:02} {minute}" if h else f"{m} {minute}"


LABEL = {
    "starting": ("Starting", "Запуск"),
    "running": ("Running", "В работе"),
    "paused": ("Paused", "На паузе"),
    "retry": ("Retrying", "Повторный запуск"),
    "error": ("Error", "Ошибка"),
    "complete": ("Complete", "Завершено"),
}


def detail_text(detail, lang):
    """Translate known controller messages without altering diagnostics in the logs."""
    messages = {
        "Архив проверен. Для старта запустите python -B run.py.":
            "Archive verified. To start, run python -B run.py.",
        "Завершаем выданные блоки.": "Finishing the outstanding blocks.",
        "На диске сохранён блок с ошибкой независимой проверки.":
            "A saved block failed independent verification.",
    }
    if lang == "ru":
        return detail
    retry = re.fullmatch(r"Повтор через (\d+) с\. (.*)", detail, re.DOTALL)
    if retry:
        delay, reason = retry.groups()
        return f"Retry in {delay} s. {messages.get(reason, reason)}"
    return messages.get(detail, detail)


def breakdown(p, lang="ru"):
    ru = lang == "ru"
    labels = {
        "mizhaev": "Мижаев V2" if ru else "Mizhaev V2",
        "rost-vigh": "Röst–Vígh",
        "other": "Без совпадения" if ru else "No match",
    }
    total = p["hits"]
    counts = p.get("byType", {})
    pending = total - sum(counts.get(key, 0) for key in labels)
    if pending:
        labels["unclassified"] = "Не проверено" if ru else "Unclassified"
    parts, rows = [], []
    for key, label in labels.items():
        count = pending if key == "unclassified" else counts.get(key, 0)
        share = 100 * count / total if total else 0
        if count:
            parts.append(f'<i class="{key}" style="width:{share:.6f}%"></i>')
        pct = num(share, 1, lang) + (" %" if ru else "%") if total else "—"
        rows.append(
            f'<li class="{key}"><span>{label}</span><b>{num(count)}</b><small>{pct}</small></li>'
        )
    note = ""
    if counts.get("other"):
        message = ("Склейки без совпадения с двумя эталонами требуют отдельной проверки." if ru
                   else "Gluings that match neither reference need a separate check.")
        note += f'<p class="muted">{message}</p>'
    if pending:
        message = ("Для части моделей тип пока не определён. См. журнал запуска." if ru
                   else "Some models have yet to be classified. See the run log.")
        note += f'<p class="detail">{message}</p>'
    legend = "Доли от всех найденных моделей" if ru else "Shares of all models found"
    return (
        '<div class="type-bar" aria-hidden="true">' + "".join(parts) + "</div>"
        f'<ul class="types" aria-label="{legend}">' + "".join(rows) + "</ul>"
        + note
    )


def render(p):
    """Emit a standalone English page plus an inert Russian translation."""
    phase = p["phase"]
    updated = dt.datetime.fromisoformat(p["updated"])
    pct = p["done"] / p["goal"] * 100
    return PAGE.substitute(
        phase=phase,
        title=f"{num(pct, 3, 'en')}% · {LABEL[phase][0]} · 8 planes",
        active=str(phase in ("starting", "running", "retry")).lower(),
        updated=int(updated.timestamp() * 1000),
        pctraw=f"{pct:.6f}",
        english=_panel(p, updated, "en"),
        russian=_panel(p, updated, "ru"),
    )


def _panel(p, updated, lang):
    def tr(en, ru):
        return ru if lang == "ru" else en

    phase = p["phase"]
    n, goal = p["done"], p["goal"]
    rate = p.get("recentRate") or 0
    device = escape(str(p.get("device") or "GPU").removeprefix("NVIDIA GeForce "))
    detail = escape(detail_text(str(p.get("detail") or ""), lang))
    eta, finish = "—", tr("Waiting for a speed estimate", "После оценки скорости")
    if n >= goal:
        eta = tr("Done", "Готово")
        finish = tr("All blocks saved", "Все блоки сохранены")
    elif phase == "running" and rate > 0:
        seconds = (goal - n) / rate
        eta = duration(seconds, lang)
        finish = tr("Around ", "Около ") + (updated + dt.timedelta(seconds=seconds)).strftime(
            tr("%H:%M · %Y-%m-%d", "%H:%M · %d.%m.%Y")
        )
    elif phase != "running":
        finish = (tr("Search suspended", "Расчёт приостановлен") if phase in ("error", "paused")
                  else tr("After startup", "После запуска"))
    genus = " · ".join(
        f"{tr('Genus', 'Род')} {escape(str(g))} — {num(v)}"
        for g, v in sorted(p.get("byGenus", {}).items(), key=lambda item: int(item[0]))
    )
    detail = f'<p class="detail">{detail}</p>' if detail else ""
    genus = f'<span class="genus">{genus}</span>' if genus else ""
    pct = n / goal * 100
    stamp = updated.strftime(tr("%Y-%m-%d · %H:%M:%S", "%d.%m.%Y · %H:%M:%S"))
    target = tr("ru", "en")
    return f"""<main>
<header><span class="tag">{tr("SZILASSI", "СИЛАШШИ")} · 06.2</span>
<small>{tr("Updated", "Обновлено")} {stamp}</small>
<a class="language" lang="{target}" hreflang="{target}" href="?lang={target}">{tr("Русский", "English")}</a></header>
<h1>{tr("One billion sets of eight planes", "Миллиард наборов восьми плоскостей")}</h1>
<div class="muted">{tr("Random search without a prescribed gluing · Any genus", "Случайный поиск без заданной склейки · Любое число ручек")}</div>
<article>
<div class="row"><h2>{device} · {tr("CPU verification", "Проверка на CPU")}</h2><span class="status" id="status">{tr(*LABEL[phase])}</span></div>
<p id="warn" hidden>{tr("No updates for over three minutes. The last saved results are shown. Check the run log.", "Обновлений нет больше трёх минут. Показаны последние сохранённые результаты. Проверьте журнал запуска.")}</p>{detail}
<div class="row amount"><span><b>{num(n)}</b> <span class="muted">{tr("of", "из")} {num(goal)}</span></span><span class="pct">{num(pct, 3, lang)}%</span></div>
<div class="rail" role="progressbar" aria-label="{tr("Progress", "Выполнено")}" aria-valuenow="{pct:.6f}" aria-valuemin="0" aria-valuemax="100"><i></i></div>
<div class="grid forecast">
<span>{tr("Speed, trials/s", "Скорость, попыток/с")}<b>{num(rate) if rate > 0 else "—"}</b><em>{tr("Based on recent blocks", "По последним блокам")}</em></span>
<span>{tr("Time remaining", "Осталось времени")}<b id="eta">{eta}</b><em id="finish">{finish}</em></span>
<span>{tr("Trials remaining", "Осталось попыток")}<b>{num(goal - n)}</b><em>{tr("Saved blocks", "Сохранено блоков")} — {num(p["blocks"])}</em></span>
</div>
<section><h2>{tr("Verified results", "Проверенные результаты")}</h2>
<div class="grid results">
<span>{tr("Models found", "Найдено моделей")}<b>{num(p["hits"])}</b></span>
<span>{tr("Successful trials", "Успешных попыток")}<b>{num(p["found"])}</b></span>
<span>{tr("No model", "Без модели")}<b>{num(p["empty"])}</b></span>
<span>{tr("Degenerate", "Вырождений")}<b>{num(p["degenerate"])}</b></span>
</div>
<div class="row types-head"><h3>{tr("Gluing types", "Типы склейки")}</h3>{genus}</div>
{breakdown(p, lang)}</section>
<div class="meta">Seed {escape(str(p["seed"]))} · {tr("Trials", "№")} {num(p["first"])} – {num(p["first"] + goal - 1)} · {tr("Restarts", "Повторных запусков")} — {num(p.get("retries", 0))}</div>
</article>
<footer>
<p>{tr("Counts include the first 10 000 000 trials from the previous series and newly saved blocks. The 10 000 pilot trials are excluded. Every model found is independently verified.", "В счётчики входят первые 10 000 000 попыток из предыдущей серии и новые сохранённые блоки. Пилотные 10 000 попыток исключены. Каждая найденная модель проходит независимую проверку.")}</p>
<p>{tr("To pause after outstanding blocks finish, run", "Для паузы после обработки выданных блоков запустите")} <code>python -B run.py --pause</code> {tr("in this folder. To resume, run", "в этой папке. Для продолжения запустите")} <code>python -B run.py --resume</code>. {tr("This page refreshes every 15 seconds. You can close it.", "Страница обновляется каждые 15 секунд. Её можно закрыть.")}</p>
<nav><a href="progress.json">{tr("JSON counters", "Счётчики JSON")}</a><a href="history.log">{tr("Run log", "Журнал запуска")}</a></nav>
</footer></main>"""


PAGE = Template("""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="refresh" content="15">
<title>$title</title>
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%23133344'/%3E%3Cpath d='M5 25L16 6L27 25ZM5 25L19 17L27 25M19 17L16 6' stroke='%2370ddcc' stroke-width='2' fill='none'/%3E%3Ccircle cx='19' cy='17' r='3' fill='%23ffcb79'/%3E%3C/svg%3E">
<style>
*{box-sizing:border-box}body{margin:0;color:#142f40;background:#f3f7f6;font:15px/1.5 "Segoe UI",Arial,sans-serif;font-variant-numeric:tabular-nums}main{max-width:910px;margin:auto;padding:clamp(18px,4vw,36px) 18px}
header,.row,nav{display:flex;align-items:center;justify-content:space-between;gap:8px 18px;flex-wrap:wrap}
.tag{color:#08685f;font-size:12px;letter-spacing:1.55px;font-weight:700}
header small{margin-left:auto}
.language{padding:5px 12px;border:1px solid #b2cfca;border-radius:8px;font-size:14px;font-weight:600;text-decoration:none}
.language:hover,.language:focus-visible{background:#e2efed}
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
<body class="$phase">
$english
<template id="ru">$russian</template>
<script>
const ru = new URLSearchParams(location.search).get("lang") === "ru";
if (ru) {
  document.documentElement.lang = "ru";
  document.querySelector("main").replaceWith(document.getElementById("ru").content);
  document.title = document.querySelector(".pct").textContent + " · " +
                   document.getElementById("status").textContent + " · 8 плоскостей";
}
document.getElementById("ru").remove();
function checkAge() {
  if (!$active || Date.now()-$updated <= 180000) return;
  document.body.classList.add("stale");
  document.getElementById("warn").hidden=false;
  document.getElementById("status").textContent=ru ? "Нет обновлений" : "No updates";
  document.getElementById("eta").textContent="—";
  document.getElementById("finish").textContent=ru ? "Прогноз устарел" : "Estimate out of date";
  document.title=ru ? "Нет обновлений · 8 плоскостей" : "No updates · 8 planes";
}
checkAge(); setInterval(checkAge,5000);
</script></body></html>""")
