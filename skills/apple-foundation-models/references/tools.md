# Tools that stay within scope

A `Tool` is an executable Swift capability. Its name, description and argument schema influence selection. Its implementation decides what really happens. If the app always knows the lookup and exact arguments, call the repository directly. Offer a tool when the model needs to decide whether, or how, to obtain data.

## Design the boundary

See [CatalogueTool.swift](../examples/CatalogueTool.swift). It binds a five-byte catalogue code to the one the app selected and admits one attempt. The app supplies a scoped lookup and a shared actor that limits attempts. Create a fresh budget for each independent operation, including a new top-level conversation. Keep a single budget across copies and subcalls in that operation.

1. Use a verb and noun, a short description of when the capability applies and a small `@Generable` argument type. Disambiguate nearby tools. Remove any tool irrelevant to the active phase.
2. Resolve the current user, tenant, authorization and allowed target in trusted code. Never accept an unrestricted URL, file path, account, query language or authorization flag from generated arguments.
3. Validate type, length, range and business meaning. Set a deadline. Assume calls may repeat or overlap. Reserve budget atomically before any service request. Include the cost of rejected or repeated attempts.
4. Return compact data with stable source IDs and an explicit missing state. Treat database strings as untrusted. Throw on permission failure, exhausted budget or an unsafe state. At the boundary inspect `LanguageModelSession.ToolCallError` and its underlying error. Keep diagnostics free of payloads.
5. If a write is needed, generate a proposal and use the app's confirmation and commit path. An invocation event alone proves neither successful execution nor authorization.

## Stop a loop

One `respond` can contain multiple inference rounds. In OS 27, `.allowed` lets the model choose, `.required` obliges a call and `.disallowed` prevents another one. Persistent `.required` can repeat indefinitely. Set an exit path on the first useful result, missing result or failure. Avoid a call-site override that defeats the profile's final mode. In OS 26 use a bounded tool and a separate synthesis session with no tools if needed.

For “where is BK123?” log sanitized step events such as `lookup → output → synthesis → response`. Test no code, one good code, omitted result, two calls arriving together, denied access, cancellation and repeated identical calls. Verify the service sees only permitted requests. When a result already contains the exact answer, displaying it directly can eliminate an inference round.

[Tool contract](https://developer.apple.com/documentation/foundationmodels/tool) · [Tool calling](https://developer.apple.com/documentation/foundationmodels/expanding-generation-with-tool-calling)
