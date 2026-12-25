# Choose how to integrate

Reuse an existing capability when its contract already fits. Extend the owning module when the same rule gains a case. Refactor first when a hidden dependency blocks safe extension. Create a new module when a distinct responsibility or lifecycle justifies the boundary.

For filtered exports, reuse the authorized query and extend the output formats. If filters live in a view, extract them behind a tested boundary first. Avoid a second copy of authorization logic.
