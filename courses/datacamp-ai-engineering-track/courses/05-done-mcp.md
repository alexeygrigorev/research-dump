# 5. Model Context Protocol (MCP) - DONE

Part of the [DRAFT DataCamp AI Engineering track plan](../README.md). Stage: 2. Agents. 6 lessons, 2–3 hours.

## Summary

Learners expose Python tools through the Model Context Protocol and call them from multiple applications. They discover advertised tool schemas, implement a local server, and connect it to the existing agent. They diagnose failed calls and connect a client to a protected HTTP server.

## Learning objectives

- Explain the roles of an MCP host, client, and server
- Discover tool schemas and call tools from a client
- Expose Python functions through a local MCP server
- Connect the agent to MCP tools and diagnose failed calls
- Use a scoped OAuth access token with a protected MCP server over Streamable HTTP

## Why here

Learners already have tools that work inside one agent. They now need a way to make those same tools available to a script and an agent without writing a separate integration for each.

## Transformation

From "my tools are tied to one application" to "I can expose and reuse them through a standard interface."

## Theory or application

Theory and application

## Build details

### Syntax / functionality involved

MCP hosts and clients, local stdio and Streamable HTTP, tool descriptions and input schemas, `tools/list`, `tools/call`, tool results, connection errors, a LangChain MCP adapter, OAuth discovery, bearer tokens, and scopes.

### How it's used in the exercises

Start with a working handbook server and an organizer's script. After inspecting the exchange, implement the same tool interface over the handbook index from course 2. Give the LangChain assistant the discovered tools and rerun its rehearsal-policy question. Compare the section IDs returned to the script and agent. In the final lesson, connect the script to a supplied protected HTTP version of the same server and fetch a section with a read-scoped token.

### Model / release

Python 3.13. `mcp==1.30.0`, `langchain==1.5.2`, `langchain-openai==1.8.5`, `langchain-mcp-adapters==0.3.2`. Use DataCamp-funded model API calls; no fixed model release is required. The workspace supplies the stdio launcher, a protected Streamable HTTP server, and a preconfigured OAuth issuer with test credentials. Provide redacted HTTP traces for grading. No external account is required.

### Source material

- **BC** Week 3 MCP introduces the protocol and local stdio transport. Its original worked example shows the connection and server implementation in `old/02-agents/50-mcp.md`.
- **FG** MCP appears in 15.6% of sampled roles.
- The MCP documentation illustrates discovery and execution. LangChain documents how to adapt discovered tools for its agents. [MCP architecture](https://modelcontextprotocol.io/docs/learn/architecture) · [LangChain MCP integration](https://docs.langchain.com/oss/python/langchain/mcp)
- The [MCP authorization specification](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization) covers HTTP discovery, access tokens, and scope errors.

## Lesson outline and source map

| Lesson | Title | Source |
| :---- | :---- | :---- |
| 5.1 | Introduction to MCP | BC `v2/03-agents/07-mcp/01-section-overview.md`, MCP architecture |
| 5.2 | MCP Clients | MCP tool discovery and execution examples |
| 5.3 | Building an MCP Server | BC `v2/03-agents/07-mcp/02-stdio-transport.md` and `old/02-agents/50-mcp.md` |
| 5.4 | MCP Tools in LangChain | LangChain MCP integration, adapted to the course 4 assistant |
| 5.5 | Debugging MCP Connections | New exercise using the handbook server and client |
| 5.6 | Authenticating to an MCP Server | MCP authorization specification and the protected handbook server |

## Detailed lesson outline

### 5.1 Introduction to MCP

The conference organizer checks rehearsal policy from a script. Speakers ask the assistant about the same policy. Both applications need to return the current handbook section and its citation ID. An MCP server exposes the course 2 handbook index through `search` and `fetch`. Each application can discover those tools and their input schemas through an MCP client. When rehearsal policy changes, the team updates the index on the server, and both applications can retrieve the revised section using the same citation ID.

Watch the organizer's script and the speaker assistant look up the rehearsal-change policy through the supplied server. Follow one request from the host application through its client to the process that owns the handbook index.

**Check.** Label the host, client, and server in the trace. Identify which component chooses the tool for the speaker's question and which reads the handbook. Confirm that both clients receive the same section ID and explain where the team would update the policy.

### 5.2 MCP Clients

Connect the organizer's script to the supplied server. List its tools and inspect the input schema for fetch. Use the client to search for rehearsal policy and fetch the section by the returned ID.

**Check.** Inspect the outgoing call and returned passage. The argument name must match the discovered schema and the section ID must come from the search response.

### 5.3 Building an MCP Server

Wrap course 3's search and fetch functions as server tools. Give each its typed arguments and description. Use the provided launcher to run the server over stdio, then point the organizer's script at it.

**Check.** From the client, discover both tools and retrieve a section added to the local handbook fixture. Match its ID and text to the new fixture entry.

### 5.4 MCP Tools in LangChain

Register the discovered handbook tools alongside the assistant's local schedule and draft tools. Ask how a speaker can change a rehearsal, then ask for their current slot.

**Check.** Inspect the server and local tool logs. The policy question must fetch the cited section from the server. The booking lookup must use the local schedule and return the fixture slot.

### 5.5 Debugging MCP Connections

Compare a call for a missing section with a call made while the server is unavailable. Use the client evidence to identify where each failure occurred and give the speaker an appropriate response.

**Check.** For a missing ID, show the server's completed lookup and its missing-section result. For the unavailable server, identify the transport failure. In both cases verify the assistant reports the missing evidence.

### 5.6 Authenticating to an MCP Server

Connect the organizer's script to the supplied Streamable HTTP handbook server. Inspect the `401` challenge, follow its protected resource metadata to the OAuth issuer, and use the provided client flow to get a token for the handbook service with read access. Retry the fetch with the token in the HTTP authorization header.

**Check.** Use the HTTP trace to distinguish a missing or expired token (`401`), a valid token without read access (`403`), and a successful fetch that returns the original handbook section ID. Confirm the denied requests never run the tool and the logs redact tokens.
