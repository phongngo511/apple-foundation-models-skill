@main
struct EvidenceChecks {
    static func main() {
        let active = CatalogueScope(collection: "east", revision: 4)
        let other = CatalogueScope(collection: "west", revision: 4)
        let stale = CatalogueScope(collection: "east", revision: 3)
        let a = Passage(id: "a", scope: active, text: "Maps can be borrowed for 14 days.")
        let b = Passage(id: "b", scope: active, text: "Books can be borrowed for 21 days.")
        let index = [
            Passage(id: "c", scope: other, text: "Maps and books for 90 days."),
            Passage(id: "d", scope: stale, text: "Maps and books for 30 days."),
            b, a
        ]
        let results = Evidence.retrieve("maps books", in: index, scope: active)
        precondition(results == [a, b])
        precondition(Evidence.retrieve("BOOKS", in: index, scope: active, limit: 1) == [b])
        precondition(Evidence.retrieve("...", in: index, scope: active).isEmpty)
        precondition(Evidence.retrieve("maps", in: index, scope: active, limit: 0).isEmpty)
        precondition(Evidence.retrieve("films", in: index, scope: active).isEmpty)
        precondition(Evidence.verify(id: "a", quote: a.text, retrieved: results, current: active) == a)
        precondition(Evidence.verify(id: "a", quote: b.text, retrieved: results, current: active) == nil)
        precondition(Evidence.verify(id: "c", quote: "90", retrieved: results, current: active) == nil)
        precondition(Evidence.verify(id: "a", quote: " ", retrieved: results, current: active) == nil)
        precondition(Evidence.verify(id: "a", quote: a.text, retrieved: [a, a], current: active) == nil)
        precondition(Evidence.verify(id: "a", quote: a.text, retrieved: results, current: other) == nil)
        precondition(Evidence.verify(id: "a", quote: a.text, retrieved: results, current: stale) == nil)
        print("Evidence checks passed")
    }
}
