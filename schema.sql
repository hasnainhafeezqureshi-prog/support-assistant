create extension if not exists vector;

create table documents (
  id bigint generated always as identity primary key,
  source text not null,
  content text not null,
  embedding vector(768)
);

alter table documents enable row level security;

grant select, insert, update, delete on public.documents to service_role;