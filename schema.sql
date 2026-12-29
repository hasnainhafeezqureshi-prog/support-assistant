create extension if not exists vector;
create table documents (
  id bigint generated always as identity primary key,
  source text not null,
  content text not null,
  embedding vector(768)
);

alter table documents enable row level security;
grant select, insert, update, delete on public.documents to service_role;


create or replace function match_documents(query_embedding vector(768), match_count int default 3)
returns table (source text, content text, similarity float)
language sql stable
as $$
  select source, content, 1 - (embedding <=> query_embedding)
  from documents
  order by embedding <=> query_embedding
  limit match_count;
$$;
grant execute on function match_documents to service_role;
select * from match_documents((select embedding from documents limit 1));