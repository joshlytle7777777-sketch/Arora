
# Main Hypercube Connector Mesh

This branch keeps the **top 3 hypercubes** intact but attaches the public connector fabric **only to the main hypercube**.

## Locked behavior
- Main hypercube only
- Other two hypercubes untouched
- Connectors attach through exposed soft-transistor points
- Registry is a starter set of **125** local/public/keyed connectors
- Registry entries are stubs unless their adapter/request shape is implemented

## Axis model
- **X axis**: connector family/class
- **Y axis**: access lane shard
- **Z axis**: time/update shard

## Notes
This mesh is a registry and routing scaffold. It does not magically bypass auth, rate limits, or terms of service.
