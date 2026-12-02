-- =====================================================================
-- Nuovi operatori: Diego e Azra
-- PRIMA crea i due account in Authentication -> Users -> Add user (con "Auto Confirm User").
-- POI incolla tutto questo nel SQL Editor e clicca Run.
-- Si può rieseguire senza creare doppioni.
-- ATTENZIONE: contiene le email, tienilo solo sul PC (non caricarlo su GitHub: il repository è pubblico).
-- =====================================================================

-- 0) Nome breve delle strutture (quello mostrato nell'app). Se è vuoto l'app usa il nome Booking.
alter table public.strutture add column if not exists nome_breve text;

-- 1) Le 6 strutture nuove: nome ufficiale Booking, pagina per lo scraper, da quando raccogliere, nome breve
insert into public.strutture (nome, url_booking, raccogli_dal, nome_breve) values
  ('Magenta Fico 2',                  'https://www.booking.com/hotel/it/b-roma2.it.html',                     date '2026-10-25', 'Magenta Fico'),
  ('Palazzo Fracassini',              'https://www.booking.com/hotel/it/b-amp-b-palazzo-fracassini.it.html',  date '2026-10-25', 'Magenta Paradiso'),
  ('Magenta Collection Panico 32',    'https://www.booking.com/hotel/it/magenta-collection-panico.it.html',   date '2026-10-25', 'Magenta Panico'),
  ('Magenta Navona Design Apartment', 'https://www.booking.com/hotel/it/magenta-luxury-coronari-2.it.html',   date '2026-10-25', 'Magenta Coronari'),
  ('TLV Navona',                      'https://www.booking.com/hotel/it/magenta-collection-navona-ii.it.html', date '2026-10-25', 'TLV Navona'),
  ('The Club Navona',                 'https://www.booking.com/hotel/it/tree-charme-navona.it.html',          date '2026-10-25', 'Club Navona')
on conflict (nome) do update
  set url_booking = excluded.url_booking, raccogli_dal = excluded.raccogli_dal, nome_breve = excluded.nome_breve;

-- 2) Profili: nome visualizzato, ruolo operatore, media calcolata su tutte le recensioni insieme
insert into public.profili (user_id, nome, ruolo, metodo_media)
select u.id, v.nome, 'operatore', 'tutte_recensioni'
from auth.users u
join (values ('d.gump92@gmail.com', 'Diego'), ('canafife20@gmail.com', 'Azra')) as v(email, nome)
  on lower(u.email) = v.email
on conflict (user_id) do update
  set nome = excluded.nome, ruolo = excluded.ruolo, metodo_media = excluded.metodo_media;

-- 3) Assegnazioni: chi segue quali strutture, recensioni conteggiate dal 1 novembre 2026
insert into public.assegnazioni (user_id, struttura_id, conta_dal)
select u.id, s.id, date '2026-11-01'
from auth.users u
join (values
        ('d.gump92@gmail.com',   'Magenta Navona Design Apartment'),
        ('d.gump92@gmail.com',   'TLV Navona'),
        ('d.gump92@gmail.com',   'The Club Navona'),
        ('canafife20@gmail.com', 'Magenta Fico 2'),
        ('canafife20@gmail.com', 'Palazzo Fracassini'),
        ('canafife20@gmail.com', 'Magenta Collection Panico 32')
     ) as v(email, struttura) on lower(u.email) = v.email
join public.strutture s on s.nome = v.struttura
on conflict (user_id, struttura_id) do update set conta_dal = excluded.conta_dal;

-- 4) Scaglioni bonus: gli stessi di Darina (media minima, bonus inverno 1 nov-31 mar, bonus estate 1 apr-31 ott)
insert into public.scaglioni (user_id, soglia, bonus_inverno, bonus_estate)
select u.id, v.soglia, v.inv, v.est
from auth.users u,
     (values (8.70, 0.00, 0.00), (8.80, 0.05, 0.05), (8.90, 0.10, 0.10), (9.00, 0.15, 0.15),
             (9.10, 0.20, 0.25), (9.20, 0.25, 0.35), (9.30, 0.30, 0.45), (9.40, 0.35, 0.55),
             (9.50, 0.40, 0.65), (9.60, 0.45, 0.75), (9.70, 0.50, 0.85), (9.80, 0.55, 0.95),
             (9.90, 0.60, 0.95), (10.00, 0.65, 0.95)) as v(soglia, inv, est)
where lower(u.email) in ('d.gump92@gmail.com', 'canafife20@gmail.com')
on conflict (user_id, soglia) do update
  set bonus_inverno = excluded.bonus_inverno, bonus_estate = excluded.bonus_estate;

-- 5) CONTROLLO FINALE: chi vede quali strutture (deve uscire una riga per ogni assegnazione)
select p.nome as operatore, p.ruolo, s.nome as struttura_booking, s.nome_breve, a.conta_dal,
       (select count(*) from public.scaglioni g where g.user_id = p.user_id) as n_scaglioni
from public.assegnazioni a
join public.profili p   on p.user_id = a.user_id
join public.strutture s on s.id = a.struttura_id
order by p.nome, s.nome;
