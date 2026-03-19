# Kafka & Elasticsearch – Interview Guide

---

## Quick Reference

| Concept | One-Liner |
|---------|-----------|
| Kafka | Distributed event streaming; publish-subscribe; topics, partitions, offsets |
| Consumer lag | How far behind consumers are from latest messages |
| Elasticsearch | Search engine; JSON docs; full-text + structured; inverted index |
| Kibana | Visualization and dashboards for Elasticsearch |

---

## Kafka

### Core Concepts
- **Topic**: Stream of records (e.g. events, logs).
- **Partition**: Topic split into partitions; parallelism; order per partition.
- **Producer**: Publishes to topic.
- **Consumer**: Subscribes; reads in consumer group; each partition consumed by one consumer.
- **Offset**: Position in partition; consumer commits offset.
- **Consumer lag**: Latest offset minus consumer's offset; high lag = falling behind.

### Top 15 Kafka Q&A

Q1: What is Kafka?
> "Distributed event streaming platform. Topics hold messages; producers publish; consumers subscribe. Used for logs, events, stream processing."

Q2: Topic vs partition?
> "Topic is a stream; partitioned for parallelism. Messages in a partition are ordered; partition key decides which partition."

Q3: Consumer group?
> "Group of consumers; each partition is consumed by one consumer in the group. Enables parallel consumption and load balancing."

Q4: What is consumer lag?
> "Latest offset in partition minus consumer's committed offset. High lag = consumer falling behind; indicates bottleneck or need to scale consumers."

Q5: How do you scale consumers?
> "Add consumers to the group; max parallel consumers = number of partitions. More partitions = more parallelism."

Q6: At-least-once vs exactly-once?
> "At-least-once: consumer may process same message twice (e.g. commit after process; crash before commit). Exactly-once: Kafka transactions or idempotent processing."

Q7: Kafka vs message queue?
> "Kafka retains messages; replay possible. Queue typically delete after consume. Kafka is log; queue is FIFO per consumer."

Q8: What is a broker?
> "Kafka server. Cluster has multiple brokers; each partition has leader and replicas across brokers."

Q9: Offset commit?
> "Consumer records progress by committing offset. Auto-commit (periodic) or manual (after process). Manual enables at-least-once control."

Q10: Kafka for Gen AI / RAG?
> "Stream events (e.g. doc ingestion, embeddings). Decouple producers (ingestion) from consumers (indexing, RAG pipeline)."

---

## Elasticsearch

### Core Concepts
- **Index**: Collection of documents (like a DB table).
- **Document**: JSON; stored and searchable.
- **Mapping**: Schema (field types); dynamic or explicit.
- **Inverted index**: Token → list of docs; enables full-text search.
- **Query DSL**: JSON query language; match, term, bool, aggregation.

### Top 15 Elasticsearch Q&A

Q1: What is Elasticsearch?
> "Distributed search engine. Store JSON docs; full-text and structured search; aggregations; used for logs, search, analytics."

Q2: Index vs document?
> "Index is a collection. Document is a JSON object. Similar to table and row, but schema-flexible."

Q3: Inverted index?
> "Token → list of doc IDs. Enables fast full-text search. Tokens from analysis (lowercase, stemming)."

Q4: Full-text vs keyword?
> "Full-text: analyzed; match 'running' with 'run'. Keyword: exact match; not analyzed. Use for IDs, categories."

Q5: What is mapping?
> "Defines field types and analysis. text for full-text; keyword for exact; long, date, etc. Can be dynamic."

Q6: match vs term query?
> "match: full-text; analyzed; relevance score. term: exact; not analyzed; for keyword fields."

Q7: bool query?
> "Combines must, should, must_not, filter. filter doesn't affect score; cacheable."

Q8: Aggregation?
> "Summarize data: buckets (terms, date_histogram), metrics (sum, avg, cardinality)."

Q9: Kafka + Elasticsearch?
> "Kafka streams logs/events; Logstash or custom consumer indexes into ES. Common in ELK stack (Elasticsearch, Logstash, Kibana)."

Q10: ES for RAG?
> "Can store vectors (dense_vector); hybrid search: full-text + vector. Or use ES for keyword, vector DB for semantic."

---

## Kafka + Elasticsearch Use Cases

- **Log pipeline**: Apps → Kafka → Logstash/Fluentd → ES → Kibana.
- **Event sourcing**: Events in Kafka; materialize to ES for querying.
- **Search + stream**: Ingest docs via Kafka; index to ES; search API.

---

## Key Talking Points

- Kafka: topics, partitions, consumer groups, lag.
- Consumer lag = falling behind; scale consumers or partitions.
- Elasticsearch: index, inverted index, full-text vs keyword.
- ELK: Elasticsearch, Logstash, Kibana.
- Kafka + ES: stream ingestion into search.
