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

create table orders (
  order_number text primary key,
  phone_last4 text not null,
  status text not null,
  expected_delivery date
);

create table tickets (
  id bigint generated always as identity primary key,
  order_number text,
  issue text not null,
  created_at timestamptz default now()
);
insert into orders values
  ('1045', '1234', 'Shipped', '2027-01-02'),
  ('1046', '5678', 'Processing', '2027-01-05'),
  ('1047', '9012', 'Delivered', '2026-12-24');
alter table orders enable row level security;
alter table tickets enable row level security;
grant select on public.orders to service_role;
grant select, insert on public.tickets to service_role;

alter table orders add column failed_attempts int not null default 0;
grant update (failed_attempts) on public.orders to service_role;