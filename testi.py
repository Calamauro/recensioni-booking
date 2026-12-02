"""Testi dell'interfaccia in italiano, inglese e russo.

Uso:  t("chiave", lingua, valore=...)   ->  testo con i segnaposto {valore} sostituiti.
I valori interni dell'app (stagioni, metodi, sezioni) restano in italiano: qui si traduce solo ciò che si vede.
"""

from __future__ import annotations

LINGUE = {"it": "🇮🇹 Italiano", "en": "🇬🇧 English", "ru": "🇷🇺 Русский"}

MESI = {
    "it": ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio",
           "agosto", "settembre", "ottobre", "novembre", "dicembre"],
    "en": ["January", "February", "March", "April", "May", "June", "July",
           "August", "September", "October", "November", "December"],
    "ru": ["январь", "февраль", "март", "апрель", "май", "июнь", "июль",
           "август", "сентябрь", "октябрь", "ноябрь", "декабрь"],
}
MESI_BREVI = {
    "it": ["gen", "feb", "mar", "apr", "mag", "giu", "lug", "ago", "set", "ott", "nov", "dic"],
    "en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
    "ru": ["янв", "фев", "мар", "апр", "май", "июн", "июл", "авг", "сен", "окт", "ноя", "дек"],
}

T: dict[str, dict[str, str]] = {
    # ------------------------------------------------------------------ generale
    "lingua": {"it": "Lingua", "en": "Language", "ru": "Язык"},
    "esci": {"it": "Esci", "en": "Log out", "ru": "Выйти"},
    "demo_badge": {"it": "DEMO · dati fittizi", "en": "DEMO · sample data", "ru": "ДЕМО · тестовые данные"},
    "nessuna_struttura": {"it": "nessuna struttura", "en": "no properties", "ru": "нет объектов"},
    "altra_struttura": {"it": "Altra struttura", "en": "Other property", "ru": "Другой объект"},

    # ------------------------------------------------------------------ demo e login
    "demo_sotto": {"it": "Recensioni e bonus a scaglioni, a colpo d'occhio",
                   "en": "Guest reviews and tiered bonus at a glance",
                   "ru": "Отзывы гостей и ступенчатый бонус — наглядно"},
    "demo_testo": {
        "it": "Monitoraggio delle recensioni e del **bonus a scaglioni stagionali** degli operatori di "
              "strutture ricettive: contagiri, andamento mensile, esclusioni e simulatore di voti.",
        "en": "Monitoring of guest reviews and the **seasonal tiered bonus** for short-term rental "
              "property managers: bonus gauge, monthly trend, review exclusions and score simulator.",
        "ru": "Мониторинг отзывов гостей и **сезонного ступенчатого бонуса** менеджеров объектов "
              "размещения: шкала бонуса, помесячная динамика, исключение отзывов и симулятор оценок."},
    "demo_info": {
        "it": "**Versione dimostrativa** con dati completamente fittizi: strutture, ospiti e recensioni sono "
              "inventati. Nessuna credenziale richiesta.",
        "en": "**Demo version** with entirely fictitious data: properties, guests and reviews are made up. "
              "No login required.",
        "ru": "**Демо-версия** с полностью вымышленными данными: объекты, гости и отзывы не настоящие. "
              "Вход без учётной записи."},
    "entra_operatrice": {"it": "👩 Entra come operatrice", "en": "👩 Sign in as property manager",
                         "ru": "👩 Войти как менеджер"},
    "entra_admin": {"it": "🛠️ Entra come amministratore", "en": "🛠️ Sign in as administrator",
                    "ru": "🛠️ Войти как администратор"},
    "demo_ruoli": {
        "it": "L'operatrice vede solo le sue strutture; l'amministratore può aprire la dashboard di ogni operatore.",
        "en": "The property manager sees only their own properties; the administrator can open any manager's dashboard.",
        "ru": "Менеджер видит только свои объекты; администратор может открыть панель любого менеджера."},
    "login_sotto": {"it": "Accedi con le credenziali che ti sono state fornite.",
                    "en": "Sign in with the credentials you have been given.",
                    "ru": "Войдите, используя выданные вам учётные данные."},
    "password": {"it": "Password", "en": "Password", "ru": "Пароль"},
    "accedi": {"it": "Accedi", "en": "Sign in", "ru": "Войти"},
    "login_errato": {"it": "Email o password non corretti.", "en": "Incorrect email or password.",
                     "ru": "Неверный email или пароль."},
    "servizio_ko": {"it": "Servizio non raggiungibile, riprova tra poco.",
                    "en": "Service unavailable, please try again shortly.",
                    "ru": "Сервис недоступен, повторите попытку позже."},
    "sessione_scaduta": {"it": "Sessione scaduta: accedi di nuovo.", "en": "Session expired: please sign in again.",
                         "ru": "Сеанс истёк: войдите снова."},

    # ------------------------------------------------------------------ dashboard
    "dashboard_di": {"it": "👤 Dashboard di", "en": "👤 Dashboard of", "ru": "👤 Панель пользователя"},
    "no_strutture": {
        "it": "Nessuna struttura assegnata a questo utente. Aggiungila nella tabella 'assegnazioni' su Supabase.",
        "en": "No properties assigned to this user. Add them to the 'assegnazioni' table in Supabase.",
        "ru": "За этим пользователем не закреплены объекты. Добавьте их в таблицу 'assegnazioni' в Supabase."},
    "no_scaglioni": {
        "it": "Nessuno scaglione bonus configurato per questo utente (tabella 'scaglioni').",
        "en": "No bonus tiers configured for this user ('scaglioni' table).",
        "ru": "Для этого пользователя не настроены пороги бонуса (таблица 'scaglioni')."},

    # ------------------------------------------------------------------ filtri
    "filtri": {"it": "⚙️ Filtri", "en": "⚙️ Filters", "ru": "⚙️ Фильтры"},
    "periodo": {"it": "Periodo", "en": "Period", "ru": "Период"},
    "p_Dall'inizio": {"it": "Dall'inizio", "en": "Since start", "ru": "С начала"},
    "p_Mese corrente": {"it": "Mese corrente", "en": "Current month", "ru": "Текущий месяц"},
    "p_Mese a scelta": {"it": "Un mese", "en": "Single month", "ru": "Один месяц"},
    "p_Intervallo personalizzato": {"it": "Intervallo personalizzato", "en": "Custom range",
                                    "ru": "Произвольный период"},
    "mese": {"it": "Mese", "en": "Month", "ru": "Месяц"},
    "mese_calcolo": {"it": "📅 Mese del calcolo", "en": "📅 Calculation month", "ru": "📅 Месяц расчёта"},
    "dal": {"it": "Dal", "en": "From", "ru": "С"},
    "al": {"it": "Al", "en": "To", "ru": "По"},
    "calcolato_su": {"it": "Periodo calcolato su", "en": "Period based on", "ru": "Период по"},
    "c_Data recensione": {"it": "Data recensione", "en": "Review date", "ru": "Дата отзыва"},
    "c_Mese soggiorno": {"it": "Mese soggiorno", "en": "Stay month", "ru": "Месяц проживания"},
    "calcolato_help": {
        "it": "Data recensione = giorno in cui l'ospite ha scritto. Mese soggiorno = mese in cui ha dormito "
              "({piattaforme} mostra solo mese e anno).",
        "en": "Review date = day the guest wrote the review. Stay month = month of the stay "
              "({piattaforme} only shows month and year).",
        "ru": "Дата отзыва — день, когда гость написал отзыв. Месяц проживания — месяц пребывания "
              "({piattaforme} показывает только месяц и год)."},
    "piattaforme_demo": {"it": "la piattaforma", "en": "the platform", "ru": "платформа"},
    "media_bonus_label": {"it": "Media per il bonus", "en": "Average for bonus", "ru": "Средняя для бонуса"},
    "m_Media delle strutture": {"it": "Media delle strutture", "en": "Average of properties",
                                "ru": "Среднее по объектам"},
    "m_Tutte le recensioni insieme": {"it": "Tutte le recensioni insieme", "en": "All reviews combined",
                                      "ru": "Все отзывы вместе"},
    "metodo_help": {
        "it": "Media delle strutture = media delle medie di ogni struttura. Tutte le recensioni insieme = media "
              "di tutti i voti.",
        "en": "Average of properties = mean of each property's average. All reviews combined = mean of all scores.",
        "ru": "Среднее по объектам — среднее из средних оценок каждого объекта. Все отзывы вместе — среднее "
              "всех оценок."},
    "scaglioni": {"it": "Scaglioni", "en": "Bonus tiers", "ru": "Шкала бонуса"},
    "s_Automatica": {"it": "Automatica", "en": "Automatic", "ru": "Автоматически"},
    "s_Inverno": {"it": "Inverno", "en": "Winter", "ru": "Зима"},
    "s_Estate": {"it": "Estate", "en": "Summer", "ru": "Лето"},
    "stag_help": {
        "it": "Automatica = stagione della fine del periodo. Inverno = 1 nov – 31 mar, Estate = 1 apr – 31 ott.",
        "en": "Automatic = season of the period end date. Winter = 1 Nov – 31 Mar, Summer = 1 Apr – 31 Oct.",
        "ru": "Автоматически — сезон по дате окончания периода. Зима — 1 ноя – 31 мар, лето — 1 апр – 31 окт."},
    "recensioni_n": {"it": "{n} recensioni", "en": "{n} reviews", "ru": "отзывов: {n}"},
    "escluse_n": {"it": "{n} escluse dal calcolo", "en": "{n} excluded from calculation",
                  "ru": "исключено из расчёта: {n}"},

    # ------------------------------------------------------------------ sezioni
    "sez_pan": {"it": "📊 Panoramica", "en": "📊 Overview", "ru": "📊 Обзор"},
    "sez_mesi": {"it": "📅 Mesi", "en": "📅 Months", "ru": "📅 Месяцы"},
    "sez_sim": {"it": "🧪 Simulatore", "en": "🧪 Simulator", "ru": "🧪 Симулятор"},
    "sez_rec": {"it": "📝 Recensioni", "en": "📝 Reviews", "ru": "📝 Отзывы"},
    "sez_stip": {"it": "💶 Stipendio", "en": "💶 Earnings", "ru": "💶 Доход"},

    # ------------------------------------------------------------------ card e contagiri
    "prossimo": {"it": "Prossimo scaglione", "en": "Next tier", "ru": "Следующий порог"},
    "mancano": {"it": "mancano {x}", "en": "{x} to go", "ru": "осталось {x}"},
    "massimo": {"it": "Massimo raggiunto ✓", "en": "Top tier reached ✓", "ru": "Максимум достигнут ✓"},
    "bonus_stag": {"it": "Bonus {stag}", "en": "{stag} bonus", "ru": "Бонус ({stag})"},
    "sim_avviso": {
        "it": "🧪 <b>Dati con simulazione</b>: {n} voti ipotetici inclusi. Senza simulazione: media {m} · bonus {b}.",
        "en": "🧪 <b>Simulated data</b>: {n} hypothetical scores included. Without simulation: "
              "average {m} · bonus {b}.",
        "ru": "🧪 <b>Данные с симуляцией</b>: учтено гипотетических оценок — {n}. Без симуляции: "
              "средняя {m} · бонус {b}."},
    "media_con_sim": {"it": "Media per il bonus con simulazione", "en": "Average for bonus (simulated)",
                      "ru": "Средняя для бонуса (симуляция)"},
    "bonus_con_sim": {"it": "Bonus {stag} con simulazione", "en": "{stag} bonus (simulated)",
                      "ru": "Бонус ({stag}), симуляция"},
    "gauge_nota": {
        "it": "La barra oro è la media {quale}, la linea blu la soglia del prossimo scaglione.",
        "en": "The gold bar is the {quale} average; the blue line is the next tier threshold.",
        "ru": "Золотая полоса — {quale} средняя оценка, синяя линия — порог следующей ступени."},
    "quale_attuale": {"it": "attuale", "en": "current", "ru": "текущая"},
    "quale_simulata": {"it": "simulata", "en": "simulated", "ru": "смоделированная"},
    "gauge_nota_sim": {
        "it": " I voti simulati si modificano o azzerano nella sezione **🧪 Simulatore**.",
        "en": " Simulated scores can be edited or cleared in the **🧪 Simulator** section.",
        "ru": " Смоделированные оценки можно изменить или сбросить в разделе **🧪 Симулятор**."},

    # ------------------------------------------------------------------ simulatore
    "sim_titolo": {"it": "Simulatore di voti", "en": "Score simulator", "ru": "Симулятор оценок"},
    "sim_testo": {
        "it": "Aggiungi fino a 10 voti ipotetici, poi tocca **Salva e simula**. Usa **{altra}** per i voti presi "
              "in strutture non tue (es. coprendo una collega). {salva} e si vedono anche in **📊 Panoramica**; "
              "non toccano i dati reali.",
        "en": "Add up to 10 hypothetical scores, then tap **Save & simulate**. Use **{altra}** for scores received "
              "at properties you don't manage (e.g. covering for a colleague). {salva} and are also reflected in "
              "**📊 Overview**; real data is never affected.",
        "ru": "Добавьте до 10 гипотетических оценок и нажмите **Сохранить и рассчитать**. Используйте "
              "**{altra}** для оценок, полученных на чужих объектах (например, при замене коллеги). {salva} и "
              "отображаются в разделе **📊 Обзор**; реальные данные не меняются."},
    "sim_salvati": {"it": "Restano salvati anche quando chiudi l'app", "en": "They are kept after you close the app",
                    "ru": "Они сохраняются после закрытия приложения"},
    "sim_non_salvati": {"it": "Non vengono salvati", "en": "They are not saved", "ru": "Они не сохраняются"},
    "struttura": {"it": "Struttura", "en": "Property", "ru": "Объект"},
    "voto": {"it": "Voto", "en": "Score", "ru": "Оценка"},
    "salva_simula": {"it": "💾 Salva e simula", "en": "💾 Save & simulate", "ru": "💾 Сохранить и рассчитать"},
    "nessuna_modifica": {"it": "Nessuna modifica da salvare", "en": "No changes to save",
                         "ru": "Нет изменений для сохранения"},
    "azzera_sim": {"it": "🗑️ Azzera simulazione", "en": "🗑️ Clear simulation", "ru": "🗑️ Сбросить симуляцию"},
    "invariato": {"it": "invariato", "en": "unchanged", "ru": "без изменений"},
    "punti_perc": {"it": "{x} punti %", "en": "{x} percentage points", "ru": "{x} п.п."},
    "media_simulata": {"it": "Media simulata", "en": "Simulated average", "ru": "Смоделированная средняя"},
    "bonus_simulato": {"it": "Bonus simulato", "en": "Simulated bonus", "ru": "Смоделированный бонус"},
    "rispetto_oggi": {"it": "{d} rispetto a oggi · {n} recensioni (+{k})",
                      "en": "{d} vs today · {n} reviews (+{k})",
                      "ru": "{d} к текущей · отзывов: {n} (+{k})"},
    "sim_del_mese": {"it": "Voti simulati di **{mese}**: valgono solo per questo mese e restano salvati.",
                     "en": "Simulated scores for **{mese}**: they apply to this month only and are kept.",
                     "ru": "Смоделированные оценки за **{mese}**: действуют только для этого месяца и сохраняются."},
    "sim_scegli_mese": {
        "it": "Il periodo scelto comprende più mesi: qui vedi i voti simulati di quei mesi. Per aggiungerli o "
              "modificarli scegli **Un mese** nei ⚙️ Filtri.",
        "en": "The selected period spans several months: the simulated scores of those months are shown here. "
              "To add or edit them, choose **Single month** in ⚙️ Filters.",
        "ru": "Выбранный период охватывает несколько месяцев: здесь показаны их смоделированные оценки. Чтобы "
              "добавить или изменить их, выберите **Один месяц** в ⚙️ Фильтрах."},
    "max_sim": {"it": "Massimo 10 voti simulati.", "en": "Maximum 10 simulated scores.",
                "ru": "Не более 10 смоделированных оценок."},
    "media_attuale": {"it": "Media attuale", "en": "Current average", "ru": "Текущая средняя"},
    "bonus_attuale": {"it": "Bonus attuale", "en": "Current bonus", "ru": "Текущий бонус"},
    "sim_vuoto": {"it": "Aggiungi un voto qui sopra e tocca Salva e simula",
                  "en": "Add a score above and tap Save & simulate",
                  "ru": "Добавьте оценку выше и нажмите «Сохранить и рассчитать»"},
    "sim_non_salvata": {"it": "Simulazione non salvata: resterà solo fino alla chiusura dell'app.",
                        "en": "Simulation not saved: it will only last until you close the app.",
                        "ru": "Симуляция не сохранена: она будет доступна только до закрытия приложения."},

    # ------------------------------------------------------------------ panoramica: tabelle
    "tab_scaglioni": {"it": "📋 Tabella scaglioni ({stag})", "en": "📋 Bonus tiers ({stag})",
                      "ru": "📋 Шкала бонуса ({stag})"},
    "media_da": {"it": "Media da", "en": "Average from", "ru": "Средняя от"},
    "bonus": {"it": "Bonus", "en": "Bonus", "ru": "Бонус"},
    "attuale_freccia": {"it": "◀ attuale", "en": "◀ current", "ru": "◀ текущий"},
    "per_struttura": {"it": "Per struttura", "en": "By property", "ru": "По объектам"},
    "recensioni": {"it": "Recensioni", "en": "Reviews", "ru": "Отзывы"},
    "media": {"it": "Media", "en": "Average", "ru": "Средняя"},
    "voti_9": {"it": "% voti ≥ 9", "en": "% scores ≥ 9", "ru": "% оценок ≥ 9"},
    "voti_7": {"it": "Voti < 7", "en": "Scores < 7", "ru": "Оценок < 7"},

    # ------------------------------------------------------------------ mesi
    "andamento": {"it": "Andamento mensile ({da} – {a})", "en": "Monthly trend ({da} – {a})",
                  "ru": "Помесячная динамика ({da} – {a})"},
    "media_per_bonus_leg": {"it": "Media per il bonus", "en": "Average for bonus", "ru": "Средняя для бонуса"},
    "mesi_nota": {
        "it": "In **oro** la media che conta per il bonus. Le recensioni di ogni mese sono nella sezione "
              "**📝 Recensioni**.",
        "en": "The **gold** bar is the average that counts towards the bonus. Each month's reviews are in the "
              "**📝 Reviews** section.",
        "ru": "**Золотым** показана средняя, учитываемая для бонуса. Отзывы за каждый месяц — в разделе "
              "**📝 Отзывы**."},
    "stagione": {"it": "Stagione", "en": "Season", "ru": "Сезон"},
    "nessuna_rec_mesi": {"it": "Ancora nessuna recensione nei mesi conteggiati.",
                         "en": "No reviews yet in the months counted.",
                         "ru": "В учитываемых месяцах отзывов пока нет."},

    # ------------------------------------------------------------------ recensioni
    "mese_per_mese": {"it": "Mese per mese", "en": "Month by month", "ru": "По месяцам"},
    "mese_per_mese_nota": {
        "it": "Tocca un mese per vedere le sue recensioni. Spunta **Escludi** per togliere una recensione dal "
              "calcolo (es. giorni di ferie o riposo), poi **Applica e ricalcola**.",
        "en": "Tap a month to see its reviews. Tick **Exclude** to remove a review from the calculation "
              "(e.g. holidays or days off), then tap **Apply & recalculate**.",
        "ru": "Нажмите на месяц, чтобы увидеть его отзывы. Отметьте **Исключить**, чтобы убрать отзыв из "
              "расчёта (например, отпуск или выходные), затем нажмите **Применить и пересчитать**."},
    "esclusa_n": {"it": "{n} esclusa", "en": "{n} excluded", "ru": "исключено: {n}"},
    "escluse_n_breve": {"it": "{n} escluse", "en": "{n} excluded", "ru": "исключено: {n}"},
    "mese_riga": {"it": "**{mese}** · {parti} · media **{m}** · bonus **{b}** ({stag}){escl}",
                  "en": "**{mese}** · {parti} · average **{m}** · bonus **{b}** ({stag}){escl}",
                  "ru": "**{mese}** · {parti} · средняя **{m}** · бонус **{b}** ({stag}){escl}"},
    "tutte_escluse": {"it": "{mese} · tutte escluse ({stag})", "en": "{mese} · all excluded ({stag})",
                      "ru": "{mese} · все исключены ({stag})"},
    "nessuna_rec_mese": {"it": "{mese} · nessuna recensione ({stag})", "en": "{mese} · no reviews ({stag})",
                         "ru": "{mese} · нет отзывов ({stag})"},
    "nessuna_rec_ancora": {"it": "Ancora nessuna recensione in questo mese.", "en": "No reviews this month yet.",
                           "ru": "В этом месяце отзывов пока нет."},
    "escludi": {"it": "Escludi", "en": "Exclude", "ru": "Исключить"},
    "escludi_help": {"it": "Non conta in medie e bonus", "en": "Not counted in averages and bonus",
                     "ru": "Не учитывается в средних и бонусе"},
    "data": {"it": "Data", "en": "Date", "ru": "Дата"},
    "soggiorno": {"it": "Soggiorno", "en": "Stay", "ru": "Проживание"},
    "ospite": {"it": "Ospite", "en": "Guest", "ru": "Гость"},
    "paese": {"it": "Paese", "en": "Country", "ru": "Страна"},
    "titolo": {"it": "Titolo", "en": "Title", "ru": "Заголовок"},
    "tipo": {"it": "Tipo", "en": "Traveller type", "ru": "Тип гостя"},
    "esclusa": {"it": "Esclusa", "en": "Excluded", "ru": "Исключён"},
    "applica": {"it": "✅ Applica e ricalcola", "en": "✅ Apply & recalculate", "ru": "✅ Применить и пересчитать"},
    "escl_salvate": {"it": "Salvato: {a} escluse, {b} riammesse. Medie e bonus ricalcolati.",
                     "en": "Saved: {a} excluded, {b} restored. Averages and bonus recalculated.",
                     "ru": "Сохранено: исключено {a}, возвращено {b}. Средние и бонус пересчитаны."},
    "escl_errore": {"it": "Impossibile salvare le esclusioni. Dettaglio tecnico: {d}",
                    "en": "Unable to save exclusions. Technical details: {d}",
                    "ru": "Не удалось сохранить исключения. Технические детали: {d}"},
    "tutte_periodo": {"it": "Tutte le recensioni del periodo ({n})", "en": "All reviews in the period ({n})",
                      "ru": "Все отзывы за период ({n})"},
    "periodo_filtri": {"it": "Il periodo si cambia dai **⚙️ Filtri** in alto.",
                       "en": "Change the period from **⚙️ Filters** at the top.",
                       "ru": "Период меняется в разделе **⚙️ Фильтры** вверху."},
    "nessuna_rec_periodo": {"it": "Nessuna recensione nel periodo scelto.", "en": "No reviews in the selected period.",
                            "ru": "За выбранный период отзывов нет."},
    "scarica_csv": {"it": "⬇️ Scarica CSV", "en": "⬇️ Download CSV", "ru": "⬇️ Скачать CSV"},

    # ------------------------------------------------------------------ stipendio
    "stip_titolo": {"it": "Calcolatore stipendio", "en": "Earnings calculator", "ru": "Калькулятор дохода"},
    "stip_testo": {
        "it": "Stima del compenso lordo del mese e di quanto resta dopo imposta e contributi (regime forfettario). "
              "Inserisci i dati e tocca **Calcola**{salva}",
        "en": "Estimate of the month's gross earnings and of the net amount after tax and social security "
              "contributions (Italian flat-rate scheme, *regime forfettario*). Enter your data and tap "
              "**Calculate**{salva}",
        "ru": "Оценка валового дохода за месяц и суммы после налога и взносов (итальянский упрощённый режим "
              "налогообложения, *regime forfettario*). Введите данные и нажмите **Рассчитать**{salva}"},
    "stip_salvati": {"it": ": restano salvati anche quando chiudi l'app.",
                     "en": ": your data is kept after you close the app.",
                     "ru": ": данные сохраняются после закрытия приложения."},
    "fissi_titolo": {
        "it": "**Compensi fissi** · una riga per ogni fisso (es. settimana e weekend). Spunta **Con bonus** solo "
              "sui fissi a cui si applica il bonus.",
        "en": "**Fixed pay** · one row per fixed fee (e.g. weekdays and weekend). Tick **Bonus applies** only for "
              "the fixed fees the bonus is applied to.",
        "ru": "**Фиксированная оплата** · одна строка на каждую ставку (например, будни и выходные). Отметьте "
              "**С бонусом** только для ставок, на которые начисляется бонус."},
    "voce": {"it": "Voce", "en": "Item", "ru": "Статья"},
    "fisso": {"it": "Fisso", "en": "Fixed fee", "ru": "Фикс. ставка"},
    "importo": {"it": "Importo €", "en": "Amount €", "ru": "Сумма €"},
    "con_bonus": {"it": "Con bonus", "en": "Bonus applies", "ru": "С бонусом"},
    "checkin_mese": {"it": "Check-in del mese", "en": "Check-ins this month", "ru": "Заселений за месяц"},
    "euro_checkin": {"it": "€ per check-in", "en": "€ per check-in", "ru": "€ за заселение"},
    "usa_bonus_app": {"it": "Usa il bonus calcolato dall'app ({b}{sim})",
                      "en": "Use the bonus calculated by the app ({b}{sim})",
                      "ru": "Использовать бонус, рассчитанный приложением ({b}{sim})"},
    "con_simulazione": {"it": ", con simulazione", "en": ", simulated", "ru": ", с симуляцией"},
    "usa_bonus_help": {
        "it": "Il bonus del periodo scelto nei filtri. Togli la spunta per inserire un bonus a mano.",
        "en": "The bonus for the period selected in the filters. Untick to enter a bonus manually.",
        "ru": "Бонус за период, выбранный в фильтрах. Снимите отметку, чтобы ввести бонус вручную."},
    "bonus_mano": {"it": "Bonus a mano (%) · usato solo senza la spunta qui sopra",
                   "en": "Manual bonus (%) · used only when the box above is unticked",
                   "ru": "Бонус вручную (%) · применяется, только если отметка выше снята"},
    "bonus_campo": {"it": "Bonus recensioni (%)", "en": "Review bonus (%)", "ru": "Бонус за отзывы (%)"},
    "bonus_campo_help": {
        "it": "Di partenza è il bonus calcolato dall'app ({b}{sim}) per il periodo dei filtri. Se scrivi un altro "
              "valore, il calcolo usa quello.",
        "en": "Pre-filled with the bonus calculated by the app ({b}{sim}) for the period in the filters. If you "
              "enter a different value, the calculation uses yours.",
        "ru": "По умолчанию — бонус, рассчитанный приложением ({b}{sim}) за период из фильтров. Если ввести другое "
              "значение, расчёт будет использовать его."},
    "torna_bonus_app": {"it": "Torna al bonus calcolato dall'app ({b})",
                        "en": "Go back to the bonus calculated by the app ({b})",
                        "ru": "Вернуться к бонусу, рассчитанному приложением ({b})"},
    "bonus_usato": {"it": "**Bonus usato: {p}%** ({da}).", "en": "**Bonus applied: {p}%** ({da}).",
                    "ru": "**Применённый бонус: {p}%** ({da})."},
    "da_app": {"it": "calcolato dall'app", "en": "calculated by the app", "ru": "рассчитан приложением"},
    "a_mano": {"it": "inserito a mano", "en": "entered manually", "ru": "введён вручную"},
    "param_fiscali": {"it": "⚙️ Parametri fiscali (regime forfettario)",
                      "en": "⚙️ Tax parameters (flat-rate scheme)",
                      "ru": "⚙️ Налоговые параметры (упрощённый режим)"},
    "coeff": {"it": "Coeff. redditività %", "en": "Profitability coefficient %", "ru": "Коэф. доходности %"},
    "coeff_help": {
        "it": "Percentuale del lordo che diventa reddito imponibile; dipende dal codice ATECO.",
        "en": "Share of gross revenue treated as taxable income; it depends on the ATECO activity code.",
        "ru": "Доля валового дохода, признаваемая налогооблагаемой; зависит от кода деятельности ATECO."},
    "imposta": {"it": "Imposta %", "en": "Substitute tax %", "ru": "Замещающий налог %"},
    "imposta_help": {
        "it": "5% nei primi 5 anni di attività (se ne hai i requisiti), poi 15%.",
        "en": "5% for the first 5 years of business (if eligible), then 15%.",
        "ru": "5% в первые 5 лет деятельности (при соблюдении условий), затем 15%."},
    "inps": {"it": "INPS %", "en": "INPS contributions %", "ru": "Взносы INPS %"},
    "inps_help": {"it": "Aliquota contributiva applicata al reddito imponibile.",
                  "en": "Social security contribution rate applied to taxable income.",
                  "ru": "Ставка социальных взносов, применяемая к налогооблагаемому доходу."},
    "calcola": {"it": "🧮 Calcola", "en": "🧮 Calculate", "ru": "🧮 Рассчитать"},
    "lordo_mese": {"it": "Lordo del mese", "en": "Monthly gross earnings", "ru": "Валовой доход за месяц"},
    "lordo_nota": {
        "it": "Bonus calcolato su {f} di fissi con bonus + {c} di check-in (prima colonna) oppure solo sui "
              "check-in (seconda colonna).",
        "en": "Bonus calculated on {f} of bonus-eligible fixed pay + {c} of check-ins (first column) or on "
              "check-ins only (second column).",
        "ru": "Бонус рассчитан на {f} фиксированной оплаты с бонусом + {c} за заселения (первый столбец) или "
              "только на заселения (второй столбец)."},
    "compensi_fissi": {"it": "Compensi fissi", "en": "Fixed pay", "ru": "Фиксированная оплата"},
    "checkin_riga": {"it": "Check-in ({n} × {t})", "en": "Check-ins ({n} × {t})", "ru": "Заселения ({n} × {t})"},
    "prima_bonus": {"it": "Totale prima del bonus", "en": "Total before bonus", "ru": "Итого до бонуса"},
    "bonus_riga": {"it": "Bonus {p}%", "en": "Bonus {p}%", "ru": "Бонус {p}%"},
    "totale_lordo": {"it": "Totale lordo", "en": "Total gross", "ru": "Итого брутто"},
    "col_fisso_ci": {"it": "Bonus fisso + check-in", "en": "Bonus on fixed pay + check-ins",
                     "ru": "Бонус на фикс. + заселения"},
    "col_solo_ci": {"it": "Bonus solo check-in", "en": "Bonus on check-ins only", "ru": "Бонус только на заселения"},
    "dopo_tasse": {"it": "Dopo imposta e contributi", "en": "After tax and contributions",
                   "ru": "После налога и взносов"},
    "imponibile_riga": {"it": "Reddito imponibile ({p}% del lordo)", "en": "Taxable income ({p}% of gross)",
                        "ru": "Налогооблагаемый доход ({p}% от брутто)"},
    "inps_riga": {"it": "INPS {p}%", "en": "INPS contributions {p}%", "ru": "Взносы INPS {p}%"},
    "imposta_riga": {"it": "Imposta sostitutiva {p}%", "en": "Substitute tax {p}%", "ru": "Замещающий налог {p}%"},
    "netto_stimato": {"it": "Netto stimato", "en": "Estimated net", "ru": "Расчётный доход нетто"},
    "netto_fisso_ci": {"it": "Netto · bonus fisso + check-in", "en": "Net · bonus on fixed + check-ins",
                       "ru": "Нетто · бонус на фикс. + заселения"},
    "netto_solo_ci": {"it": "Netto · bonus solo check-in", "en": "Net · bonus on check-ins only",
                      "ru": "Нетто · бонус только на заселения"},
    "lordo_x": {"it": "lordo {x}", "en": "gross {x}", "ru": "брутто {x}"},
    "stip_nota": {
        "it": "Stima indicativa su base mensile: nella realtà imposta e contributi si versano a saldo e acconto e i "
              "contributi si deducono nell'anno in cui sono pagati. Per i valori esatti fa fede il commercialista.",
        "en": "Indicative monthly estimate: in practice tax and contributions are paid as balance and advance "
              "payments, and contributions are deductible in the year they are paid. Your accountant's figures "
              "prevail.",
        "ru": "Ориентировочный месячный расчёт: на практике налог и взносы уплачиваются в виде окончательного "
              "платежа и авансов, а взносы вычитаются в году их уплаты. Точные суммы определяет бухгалтер."},
    "stip_non_salvato": {"it": "Dati dello stipendio non salvati: restano solo fino alla chiusura dell'app.",
                         "en": "Earnings data not saved: it will only last until you close the app.",
                         "ru": "Данные о доходе не сохранены: они будут доступны только до закрытия приложения."},

    # ------------------------------------------------------------------ piè di pagina
    "ultimo_agg": {"it": "Ultimo aggiornamento dati: {quando} · {n} recensioni nuove",
                   "en": "Last data update: {quando} · {n} new reviews",
                   "ru": "Последнее обновление данных: {quando} · новых отзывов: {n}"},
    "nota_media": {
        "it": "La media qui è la media semplice delle recensioni nel periodo: il punteggio mostrato da {p} usa un "
              "calcolo diverso (ultimi 36 mesi).",
        "en": "The average shown here is the simple mean of the reviews in the period: the score displayed by {p} "
              "uses a different calculation (last 36 months).",
        "ru": "Здесь показано простое среднее отзывов за период: рейтинг на {p} рассчитывается иначе "
              "(за последние 36 месяцев)."},
    "le_piattaforme": {"it": "le piattaforme", "en": "the platforms", "ru": "платформах"},
}


def t(chiave: str, lingua: str, **valori) -> str:
    voce = T.get(chiave)
    if voce is None:
        return chiave
    testo = voce.get(lingua) or voce["it"]
    return testo.format(**valori) if valori else testo


# =====================================================================================================
# TÜRKÇE (tr) — terminoloji: konaklama tesisi / tesis yöneticisi, misafir yorumu, puan, kademeli prim,
# check-in, brüt / net, vergi matrahı. İtalyan vergi kavramları (regime forfettario, INPS, ATECO)
# kısa açıklamayla ve özgün adlarıyla bırakıldı.
# =====================================================================================================
LINGUE["tr"] = "🇹🇷 Türkçe"
MESI["tr"] = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz",
              "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]
MESI_BREVI["tr"] = ["Oca", "Şub", "Mar", "Nis", "May", "Haz", "Tem", "Ağu", "Eyl", "Eki", "Kas", "Ara"]

_TR = {
    "lingua": "Dil",
    "esci": "Çıkış yap",
    "demo_badge": "DEMO · örnek veriler",
    "nessuna_struttura": "atanmış tesis yok",
    "altra_struttura": "Başka tesis",
    "demo_sotto": "Misafir yorumları ve kademeli prim, tek bakışta",
    "demo_testo": "Konaklama tesisi yöneticileri için misafir yorumlarının ve **sezona göre kademeli primin** takibi: "
                  "prim göstergesi, aylık gidişat, yorum hariç tutma ve puan simülatörü.",
    "demo_info": "**Demo sürümü**: tüm veriler hayalidir; tesisler, misafirler ve yorumlar gerçek değildir. "
                 "Giriş bilgisi gerekmez.",
    "entra_operatrice": "👩 Tesis yöneticisi olarak gir",
    "entra_admin": "🛠️ Yönetici (admin) olarak gir",
    "demo_ruoli": "Tesis yöneticisi yalnızca kendi tesislerini görür; admin her yöneticinin panelini açabilir.",
    "login_sotto": "Size verilen giriş bilgileriyle oturum açın.",
    "password": "Şifre",
    "accedi": "Giriş yap",
    "login_errato": "E-posta veya şifre hatalı.",
    "servizio_ko": "Hizmete şu anda ulaşılamıyor, lütfen biraz sonra tekrar deneyin.",
    "sessione_scaduta": "Oturumunuzun süresi doldu: lütfen yeniden giriş yapın.",
    "dashboard_di": "👤 Görüntülenen panel",
    "no_strutture": "Bu kullanıcıya atanmış tesis yok. Supabase'deki 'assegnazioni' tablosuna ekleyin.",
    "no_scaglioni": "Bu kullanıcı için prim kademesi tanımlanmamış ('scaglioni' tablosu).",
    "filtri": "⚙️ Filtreler",
    "periodo": "Dönem",
    "p_Dall'inizio": "Başlangıçtan beri",
    "p_Mese corrente": "Bu ay",
    "p_Mese a scelta": "Tek bir ay",
    "p_Intervallo personalizzato": "Özel tarih aralığı",
    "mese": "Ay",
    "mese_calcolo": "📅 Hesaplama ayı",
    "dal": "Başlangıç",
    "al": "Bitiş",
    "calcolato_su": "Dönem neye göre",
    "c_Data recensione": "Yorum tarihi",
    "c_Mese soggiorno": "Konaklama ayı",
    "calcolato_help": "Yorum tarihi: misafirin yorumu yazdığı gün. Konaklama ayı: misafirin kaldığı ay "
                      "({piattaforme} yalnızca ay ve yılı gösterir).",
    "piattaforme_demo": "platform",
    "media_bonus_label": "Prime esas ortalama",
    "m_Media delle strutture": "Tesis ortalamalarının ortalaması",
    "m_Tutte le recensioni insieme": "Tüm yorumlar birlikte",
    "metodo_help": "Tesis ortalamalarının ortalaması: her tesisin ortalaması ayrı hesaplanır, sonra bunların "
                   "ortalaması alınır. Tüm yorumlar birlikte: bütün puanların tek bir ortalaması.",
    "scaglioni": "Prim kademeleri",
    "s_Automatica": "Otomatik",
    "s_Inverno": "Kış",
    "s_Estate": "Yaz",
    "stag_help": "Otomatik: dönemin bitiş tarihine göre sezon seçilir. Kış: 1 Kasım – 31 Mart, "
                 "Yaz: 1 Nisan – 31 Ekim.",
    "recensioni_n": "{n} yorum",
    "escluse_n": "{n} yorum hesaplama dışı",
    "sez_pan": "📊 Genel bakış",
    "sez_mesi": "📅 Aylar",
    "sez_sim": "🧪 Simülatör",
    "sez_rec": "📝 Yorumlar",
    "sez_stip": "💶 Kazanç",
    "prossimo": "Sonraki kademe",
    "mancano": "{x} kaldı",
    "massimo": "En üst kademeye ulaşıldı ✓",
    "bonus_stag": "Prim ({stag})",
    "sim_avviso": "🧪 <b>Simülasyonlu veriler</b>: {n} varsayımsal puan dahil. Simülasyon olmadan: "
                  "ortalama {m} · prim {b}.",
    "media_con_sim": "Prime esas ortalama (simülasyonlu)",
    "bonus_con_sim": "Prim ({stag}, simülasyonlu)",
    "gauge_nota": "Altın renkli çubuk {quale} ortalamayı, mavi çizgi bir sonraki kademenin eşiğini gösterir.",
    "quale_attuale": "güncel",
    "quale_simulata": "simülasyonlu",
    "gauge_nota_sim": " Simülasyon puanlarını **🧪 Simülatör** bölümünden değiştirebilir veya silebilirsiniz.",
    "sim_titolo": "Puan simülatörü",
    "sim_testo": "En fazla 10 varsayımsal puan ekleyin, ardından **Kaydet ve hesapla**'ya dokunun. Size ait olmayan "
                 "bir tesiste aldığınız puanlar için (ör. bir meslektaşınızın yerine bakarken) **{altra}** seçin. "
                 "{salva} ve **📊 Genel bakış** bölümüne de yansır; gerçek veriler değişmez.",
    "sim_salvati": "Puanlar uygulamayı kapattıktan sonra da saklanır",
    "sim_non_salvati": "Puanlar kaydedilmez",
    "struttura": "Tesis",
    "voto": "Puan",
    "salva_simula": "💾 Kaydet ve hesapla",
    "nessuna_modifica": "Kaydedilecek değişiklik yok",
    "azzera_sim": "🗑️ Simülasyonu sıfırla",
    "invariato": "değişmedi",
    "punti_perc": "{x} yüzde puan",
    "media_simulata": "Simülasyonlu ortalama",
    "bonus_simulato": "Simülasyonlu prim",
    "rispetto_oggi": "bugüne göre {d} · {n} yorum (+{k})",
    "sim_del_mese": "**{mese}** ayına ait simülasyon puanları: yalnızca bu ay için geçerlidir ve saklanır.",
    "sim_scegli_mese": "Seçilen dönem birden fazla ayı kapsıyor: burada o aylara ait simülasyon puanları "
                       "gösterilir. Eklemek veya değiştirmek için ⚙️ Filtreler'den **Tek bir ay** seçin.",
    "max_sim": "En fazla 10 simülasyon puanı eklenebilir.",
    "media_attuale": "Güncel ortalama",
    "bonus_attuale": "Güncel prim",
    "sim_vuoto": "Yukarıya bir puan ekleyip Kaydet ve hesapla'ya dokunun",
    "sim_non_salvata": "Simülasyon kaydedilemedi: yalnızca uygulamayı kapatana kadar geçerli olacak.",
    "tab_scaglioni": "📋 Prim kademeleri ({stag})",
    "media_da": "Ortalama (en az)",
    "bonus": "Prim",
    "attuale_freccia": "◀ güncel",
    "per_struttura": "Tesis bazında",
    "recensioni": "Yorum",
    "media": "Ortalama",
    "voti_9": "% puan ≥ 9",
    "voti_7": "Puan < 7",
    "andamento": "Aylık gidişat ({da} – {a})",
    "media_per_bonus_leg": "Prime esas ortalama",
    "mesi_nota": "**Altın** renkli çubuk prime esas alınan ortalamadır. Her ayın yorumları **📝 Yorumlar** "
                 "bölümündedir.",
    "stagione": "Sezon",
    "nessuna_rec_mesi": "Hesaba katılan aylarda henüz yorum yok.",
    "mese_per_mese": "Ay ay",
    "mese_per_mese_nota": "Yorumlarını görmek için bir aya dokunun. Bir yorumu hesaplama dışında bırakmak için "
                          "**Hariç tut**'u işaretleyin (ör. izin veya tatil günleri), ardından "
                          "**Uygula ve yeniden hesapla**'ya dokunun.",
    "esclusa_n": "{n} hariç",
    "escluse_n_breve": "{n} hariç",
    "mese_riga": "**{mese}** · {parti} · ortalama **{m}** · prim **{b}** ({stag}){escl}",
    "tutte_escluse": "{mese} · tümü hariç tutuldu ({stag})",
    "nessuna_rec_mese": "{mese} · yorum yok ({stag})",
    "nessuna_rec_ancora": "Bu ay henüz yorum yok.",
    "escludi": "Hariç tut",
    "escludi_help": "Ortalamaya ve prime dahil edilmez",
    "data": "Tarih",
    "soggiorno": "Konaklama",
    "ospite": "Misafir",
    "paese": "Ülke",
    "titolo": "Başlık",
    "tipo": "Misafir tipi",
    "esclusa": "Hariç",
    "applica": "✅ Uygula ve yeniden hesapla",
    "escl_salvate": "Kaydedildi: {a} yorum hariç tutuldu, {b} yorum geri alındı. Ortalamalar ve prim yeniden "
                    "hesaplandı.",
    "escl_errore": "Hariç tutulan yorumlar kaydedilemedi. Teknik ayrıntı: {d}",
    "tutte_periodo": "Dönemdeki tüm yorumlar ({n})",
    "periodo_filtri": "Dönemi yukarıdaki **⚙️ Filtreler** bölümünden değiştirebilirsiniz.",
    "nessuna_rec_periodo": "Seçilen dönemde yorum yok.",
    "scarica_csv": "⬇️ CSV indir",
    "stip_titolo": "Kazanç hesaplayıcı",
    "stip_testo": "Aylık brüt kazancın ve vergi ile sosyal güvenlik primleri düşüldükten sonra kalan tutarın tahmini "
                  "(İtalya'daki götürü vergi rejimi, *regime forfettario*). Bilgileri girip **Hesapla**'ya "
                  "dokunun{salva}",
    "stip_salvati": ": bilgiler uygulamayı kapattıktan sonra da saklanır.",
    "fissi_titolo": "**Sabit ücretler** · her sabit ücret için bir satır (ör. hafta içi ve hafta sonu). Prim yalnızca "
                    "**Primli** olarak işaretlediğiniz sabit ücretlere uygulanır.",
    "voce": "Kalem",
    "fisso": "Sabit ücret",
    "importo": "Tutar €",
    "con_bonus": "Primli",
    "checkin_mese": "Bu ayki check-in sayısı",
    "euro_checkin": "Check-in başına €",
    "usa_bonus_app": "Uygulamanın hesapladığı primi kullan ({b}{sim})",
    "con_simulazione": ", simülasyonlu",
    "usa_bonus_help": "Filtrelerde seçilen döneme ait prim. Primi elle girmek için işareti kaldırın.",
    "bonus_mano": "Elle girilen prim (%) · yalnızca yukarıdaki işaret kaldırıldığında kullanılır",
    "bonus_campo": "Yorum primi (%)",
    "bonus_campo_help": "Başlangıçta filtrelerdeki dönem için uygulamanın hesapladığı prim ({b}{sim}) yazılıdır. "
                        "Farklı bir değer girerseniz hesaplamada sizin değeriniz kullanılır.",
    "torna_bonus_app": "Uygulamanın hesapladığı prime geri dön ({b})",
    "bonus_usato": "**Uygulanan prim: %{p}** ({da}).",
    "da_app": "uygulama hesapladı",
    "a_mano": "elle girildi",
    "param_fiscali": "⚙️ Vergi ayarları (götürü vergi rejimi)",
    "coeff": "Kârlılık katsayısı %",
    "coeff_help": "Brüt gelirin vergiye tabi sayılan kısmı; faaliyet koduna (ATECO) göre değişir.",
    "imposta": "İkame vergisi %",
    "imposta_help": "Faaliyetin ilk 5 yılında (şartlar sağlanıyorsa) %5, sonrasında %15.",
    "inps": "INPS primi %",
    "inps_help": "Vergi matrahına uygulanan sosyal güvenlik prim oranı (İtalya, INPS).",
    "calcola": "🧮 Hesapla",
    "lordo_mese": "Aylık brüt kazanç",
    "lordo_nota": "Prim; birinci sütunda {f} tutarındaki primli sabit ücret + {c} tutarındaki check-in üzerinden, "
                  "ikinci sütunda yalnızca check-in'ler üzerinden hesaplanmıştır.",
    "compensi_fissi": "Sabit ücretler",
    "checkin_riga": "Check-in ({n} × {t})",
    "prima_bonus": "Prim öncesi toplam",
    "bonus_riga": "Prim %{p}",
    "totale_lordo": "Brüt toplam",
    "col_fisso_ci": "Prim: sabit ücret + check-in",
    "col_solo_ci": "Prim: yalnızca check-in",
    "dopo_tasse": "Vergi ve primler düşüldükten sonra",
    "imponibile_riga": "Vergi matrahı (brütün %{p}'si)",
    "inps_riga": "INPS primi %{p}",
    "imposta_riga": "İkame vergisi %{p}",
    "netto_stimato": "Tahmini net",
    "netto_fisso_ci": "Net · prim: sabit ücret + check-in",
    "netto_solo_ci": "Net · prim: yalnızca check-in",
    "lordo_x": "brüt {x}",
    "stip_nota": "Aylık bazda yaklaşık bir tahmindir: gerçekte vergi ve primler yıl sonu ödemesi ve avanslar halinde "
                 "ödenir; primler ödendikleri yıl matrahtan düşülür. Kesin tutarlar için muhasebecinizin "
                 "hesapları esas alınır.",
    "stip_non_salvato": "Kazanç bilgileri kaydedilemedi: yalnızca uygulamayı kapatana kadar geçerli olacak.",
    "ultimo_agg": "Son veri güncellemesi: {quando} · {n} yeni yorum",
    "nota_media": "Buradaki ortalama, dönemdeki yorumların basit ortalamasıdır: {p} üzerinde gösterilen puan farklı "
                  "hesaplanır (son 36 ay).",
    "le_piattaforme": "platformlar",
}
for _k, _v in _TR.items():
    T[_k]["tr"] = _v
