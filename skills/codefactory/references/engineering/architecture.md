# Design module boundaries

Map entry points, policy owners, storage and external systems. Follow one successful request and one failure. Favor deep modules that hide significant implementation behind a small stable interface. Keep transactions near the invariant they protect. Look for dependency cycles, exposed internal types and callers that must coordinate several steps in order.

Sketch a smaller alternative and compare the number of places that must change for the next realistic requirement.
