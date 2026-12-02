-- =====================================================================
-- Simulatore: i voti simulati diventano "per mese"
-- Da eseguire UNA VOLTA nel SQL Editor di Supabase (dopo simulazioni.sql).
-- I voti simulati già salvati vengono assegnati a NOVEMBRE 2026.
-- =====================================================================
alter table public.simulazioni add column if not exists mese date;

update public.simulazioni set mese = date '2026-11-01' where mese is null;

alter table public.simulazioni alter column mese set not null;
alter table public.simulazioni drop constraint if exists simulazioni_mese_primo_giorno;
alter table public.simulazioni add constraint simulazioni_mese_primo_giorno
    check (extract(day from mese) = 1);

-- chiave: per ogni utente, dashboard e mese, al massimo 10 voti (ordine 0-9)
alter table public.simulazioni drop constraint if exists simulazioni_pkey;
alter table public.simulazioni add primary key (user_id, operatore_id, mese, ordine);
