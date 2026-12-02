-- =====================================================================
-- Aggiunge il turco (tr) alle lingue ammesse nella tabella preferenze.
-- Da eseguire UNA VOLTA nel SQL Editor di Supabase.
-- =====================================================================
alter table public.preferenze drop constraint if exists preferenze_lingua_check;
alter table public.preferenze add constraint preferenze_lingua_check
    check (lingua in ('it', 'en', 'ru', 'tr'));
