ALTER TABLE public.students ADD COLUMN IF NOT EXISTS nis TEXT;
CREATE UNIQUE INDEX IF NOT EXISTS students_nis_key ON public.students(nis) WHERE nis IS NOT NULL;
