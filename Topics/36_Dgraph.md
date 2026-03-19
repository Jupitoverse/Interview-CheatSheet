# Dgraph – Interview Guide

---

## Quick Reference

| Concept | One-Liner |
|---------|-----------|
| Dgraph | Graph database; native GraphQL; distributed; RDF triples |
| GraphQL | Query language; schema; resolvers |
| Graph DB | Nodes and edges; relationships as first-class |

---

## Core Concepts

### 1. Dgraph Overview
- Native graph database; stores nodes and edges.
- GraphQL+- (extension) and GraphQL API.
- Distributed; horizontally scalable.
- RDF-style: subject-predicate-object triples.

### 2. When to Use
- Relationship-heavy data: social, recommendations, knowledge graphs.
- Traversals: "friends of friends", "path between A and B".
- When SQL joins become complex.

### 3. vs Relational
- Relational: tables, foreign keys, joins.
- Graph: nodes, edges; relationship queries are natural.

---

## Top 15 Interview Q&A

Q1: What is Dgraph?
> "Native graph database. Nodes and edges; GraphQL API. Distributed; good for relationship-heavy data."

Q2: Graph DB vs relational?
> "Graph: relationships as first-class; traverse edges efficiently. Relational: tables, joins. Graph better for 'friends of friends', paths, recommendations."

Q3: When use Dgraph?
> "Social graphs, recommendations, knowledge graphs, fraud detection. When you query relationships and traversals frequently."

Q4: What is GraphQL in Dgraph?
> "Dgraph exposes GraphQL API. Schema defines types and relationships. Queries fetch nodes and follow edges in one request."

Q5: Dgraph vs Neo4j?
> "Both graph DBs. Dgraph: GraphQL, distributed, open-source. Neo4j: Cypher, mature ecosystem, enterprise."

Q6: What is a triple?
> "Subject-predicate-object. E.g. (Alice)-[knows]->(Bob). RDF-style; Dgraph stores as directed edges."

Q7: Traversal?
> "Following edges from node to node. E.g. 2-hop: friends of friends. Graph DBs optimize for this."

Q8: Dgraph for knowledge graph?
> "Store entities as nodes; relations as edges. Query: 'all papers by authors who cited X'. Natural for RAG over knowledge graphs."

Q9: Dgraph + Gen AI?
> "Knowledge graph as structured context. Retrieve subgraph for query; feed to LLM. Or use for entity resolution, recommendations."

Q10: Schema in Dgraph?
> "Define types and predicates. Types have fields (scalar or relations). Dgraph uses schema for indexing and validation."

---

## Key Talking Points

- Dgraph: graph DB; nodes and edges.
- GraphQL API; distributed.
- Use for relationships, traversals, knowledge graphs.
- Alternative to Neo4j; different query language.
