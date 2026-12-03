---
myst:
  html_meta:
    description: Confdb-schema assertion reference. Define granular access and constraints for configuration databases.
---

(reference-assertions-confdb-schema)=
# confdb-schema

The confdb-schema assertion acts as a contract that allows us to define granular views onto a custom configuration namespace that can be evolved separately from the persisted configuration data. This decouples the configurations exposed to snaps from the stored data, making it easier to evolve the data's schema without requiring snaps to change with it. The rules also support other useful features for controlling configurations such as fine-grained access control, cross-snap configuration and applying constraints on configuration values.

The assertion is composed of two main elements: a `views` header and a storage schema. The `views` header contains sets of rules that each expose a "view" onto the configuration namespace. In practice, these look like mappings of request paths to storage paths. When a snap accesses a particular confdb path, snapd matches it to a rule's request path and uses the corresponding storage path to access the configuration data in its storage. The storage schema, defined in the body of the assertion, describes the schema that the stored data must conform to in order to be accepted. This schema is expressed as types and constraints in JSON format.

In a sense, this assertion provides two schemas: the rules in each view act as a schema describing the "public" configuration space that snaps interact with, while the body of the assertion describes the schema of the stored data.

## confdb-schema assertion fields

The format of the confdb-schema assertion is as follows:

```yaml
type:         confdb-schema
account-id:   <account-id>
authority-id: <authority account-id>
name:         <confdb-schema name>
summary:      <description of schema>
views:
  <view name>:
    summary:  <description of view>
    parameters:
      <parameter>:
        summary: <description of filter parameter>                        # optional
        presence: <optional|required|required-on-write|required-on-read>  # defaults to optional
      ...
    rules:
      -
        request: <request path>             # optional, defaults to storage
        storage: <storage path>
        access:  <read|write|read-write>    # optional, defaults to read-write
        content:                            # optional, shorthand for a new nested rule
            -
              request: <path suffix>
              storage: <path suffix>
            ...
        ...
  ...
timestamp:          <UTC datetime>
sign-key-sha3-384:  <key id>                # Encoded key id of signing key

{
  "storage": {
    "schema": {
      ...
    }
  }
}

<signature>                                 # Encoded signature
```

The `views` header can have any number of views, each with a fine-grained set of rules and access controls tailored to a specific use case. Each view must contain a `rules` list with each rule describing how a particular configuration can be accessed from outside the system and where snapd should store and retrieve it:

- **`request`** (*optional*)
    A path describing how the configuration can be accessed. The path parts are separated by dots or square brackets, corresponding to maps or arrays being accessed. If omitted, defaults to the storage path. May contain placeholder path parts wrapped in curly brackets (see example) which match any request value. The placeholder value is mapped to an equally named placeholder in the storage path.
- **`storage`** (*required*)
    A path to a stored JSON value, following the same syntax as the `request` path. Must not be prohibited by the storage schema declared in the body. May contain placeholder path parts matching the ones in the request path.
    Storage path parts can be followed by field filters with the syntax `[.field={param}]` where `.field` is a field in the map and `{param}` is a parameter that the user can constrain to filter subsequent data.
- **`access`** (*optional*)
    Access control for the given rule. Can be read-only, write-only or read-write. If omitted, defaults to read-write.
- **`content`** (*optional*)
    Describes a nested rule that will be created with the parent's rule `request` and `storage` paths as prefixes. The `access` value is inherited from the parent and cannot be overridden.

Several rules in a view can have the same `request` path, as long as at most one of them allows reading (that is, its `access` is `read` or `read-write`). Any number of write-only rules can share it.

Views can contain a `parameters` map to declare parameter names that can be used to constrain field filters. Parameters used in field filters must be declared, unlike path placeholders which can be used to filter without being declared as filtering parameters. Each parameter is a map that can have two fields:
- **`summary`** (optional) Provides context on how the parameter may be used to filter data.
- **`presence`** (optional) Determines whether the parameter must be constrained by the user or not and, if it must, whether it's required for reading, writing or both. Defaults to `optional`, in which case the parameter may be unconstrained.

An example of this assertion is:

```yaml
type:         confdb-schema
authority-id: acme
account-id:   acme
name:         robot
summary:      Configure a robot's sensors and actuators
timestamp:    2025-04-02T19:31:32Z
views:
  accelerometer-admin:
    summary: Control the accelerometer parameters
    rules:
      -
        request: accelerometers.{sensor}
        storage: v1.sensors.accelerometers.{sensor}
        content:
          -
            storage: sample-rate
          -
            storage: low-pass-filter-cutoff

  actuator-admin:
    summary: Control actuator movement parameters
    parameters:
      mode:
        presence: optional
        summary: "Query actuator state based on mode (\"auto\" or \"manual\")"

    rules:
      -
        request: actuators.{act}
        storage: v1.actuators.{act}[.mode={mode}]
        content:
          -
            storage: mode
          -
            storage: manual-speed
          -
            storage: auto-max-speed

body-length: 1361
sign-key-sha3-384: 74KHeq1foV...

{
  "storage": {
    "aliases": {
      "gadget-name": {
        "type": "string",
        "pattern": "^[a-z](?:-?[a-z0-9])*$"
      }
    },
    "schema": {
      "v1": {
        "schema": {
          "actuators": {
            "keys": "${gadget-name}",
            "values": {
              "schema": {
                "auto-max-speed": {
                  "type": "number",
                  "min": 0.1
                },
                "manual-speed": {
                  "type": "number",
                  "min": 0.1
                },
                "mode": {
                  "type": "string",
                  "choices": [
                    "manual",
                    "auto"
                  ]
                }
              }
            }
          },
          "sensors": {
            "schema": {
              "accelerometers": {
                "keys": "${gadget-name}",
                "values": {
                  "schema": {
                    "low-pass-filter-cutoff": "number",
                    "sample-rate": {
                      "type": "int",
                      "choices": [
                        100,
                        500,
                        800
                      ]
                    }
                  }
                }
              }
            }
          }
        }
      }
    }
  }
}

AcLBcwQAAQoAHRYhBNZz2pAPEwnvCBlCWDJ7flC3CTN3BQJn0/muAAoJEDJ7flC3CTN3abMQAKde
pq2emmvcElyUfJhfCXw391X5UC8rMGeHm4vUKfFDRGCeplyFFmVaiyIZ4d39NQr38wI5r9yLJB1W
...
```

```{note}
Snapd requires the storage schema in the assertion body to be indented with 2 spaces and have its entries sorted by key. The example above is not sorted, to keep it readable. See the [Storage schema section](https://snapcraft.io/docs/how-to-guides/manage-snaps/configure-snaps-with-confdb/#storage-schema) of the snap documentation for instructions on how to produce the required format.
```

As can be seen in the example, the schema is expressed as a set of nested JSON objects with types and constraints. All keys are optional such that a partial or empty configuration is considered valid and values can be any JSON value, except `null`.
There are seven predefined types: `map`, `array`, `string`, `int`, `number`, `bool` and `any`. In addition to those types, user-defined types can also be introduced and later referred to by wrapping the name with ``${...}``. We'll describe these types and their constraints in detail below.

Typically, a type will look like:

```
{
  "type": "some-type",
  "some-constraint": ...
}
```

If no constraints are required, the type may be a simple string. For instance, `int` in this example:

```
{
  "type": "map",                # "complex" type definition as map
  "schema": {
    "sequence": "int"           # "simple" type definition as string
  }
}
```

All storage schemas start with a map with a single storage field under which should be a map with one or two special keys: a mandatory `schema` key and an optional `aliases` key. The `schema` defines the expected data format. The `aliases` field is a map of new type definitions built on the existing types and constraints. We’ll expand on user-defined types in the next section. It’s worth noting that these rules are specific to the top level storage map and do not apply to nested maps. Aliases cannot be defined in any other maps and, also unlike the top-level map, nested maps can constrain their keys and values in ways other than a `schema` constraint.

## Schema Types

### Map
Maps can take two forms. The first defines a `schema` constraint, which associates expected keys to the types their values may take. This can be augmented by a `required` constraint to express a set or sets of key combinations that must be present.

```
{
  "type": "map",
  "schema": {
    "name": "string",
    "revision": "int",
    "version": "string"
  },
  "required": [["name", "revision"]]
}
```

The schema above is correct but can be simplified in two ways. First, the `map` type is the default type when the type key is omitted. Second, in cases where there is only a single required alternative, it can be listed as a non-nested list. So the simpler equivalent schema is:

```
{
  "schema": {
    "name": "string",
    "revision": "int",
    "version": "string"
  },
  "required": ["name", "revision"]
}
```

Alternatively, maps can also be constrained without a strict schema. It’s possible to simply declare the types that keys and/or values must match, using the constraints `keys` and `values`. The type used in `keys` must be either `string` or an alias reference based on `string`.

```
{
  "keys": "string",
  "values": "int"
}
```

### String

Strings can be constrained using regular expression patterns.

```
{
  "type": "string",
  "pattern": "^(\\d+\\.)?(\\d+\\.)?(\\d+)$"
}
```

Alternatively, we can list accepted values:

```
{
  "type": "string",
  "choices": ["2.69", "2.68.3", "3"]
}
```

### Array

The `array` type requires a `values` constraint to define its elements’ type. It also permits setting the `unique` constraint to true, if we want all values to be distinct:

```
{
  "type": "array",
  "values": "int",
  "unique": true
}
```

Elements are not limited to scalars. Any type can be used, including maps:

```
{
  "type": "array",
  "values": {
    "schema": {
      "name": "string",
      "revision": "int"
    }
  }
}
```

### Number and Int
The `number` and `int` types work in a similar fashion, with the difference that `number` allows floating point numbers and `int` only allows integers. Both types support the optional constraints `min` and `max`:

```
{
  "type": "number",
  "min": 1.337,
  "max": 3.14
}
```

```
{
  "type": "int",
  "min": 5,
  "max": 11
}
```

Alternatively, we can list the accepted values with `choices`:

```
{
  "type": "int",
  "choices": [100, 500, 800]
}
```

The `choices` constraint cannot be combined with `min` or `max`.

### Boolean
The `bool` type accepts the `true` or `false` values and does not support any constraints.

```
{
  "type": "bool"
}
```

### Any
The `any` type accepts any JSON value other than `null`.

```
{
  "type": "any"
}
```

### Alternative Types
Type definitions can also take the form of a list of alternative types. When validating data against alternatives, each type is tried in order until one accepts the input data.

```
{
  "schema": {
    "version": ["string", "number"]
  }
}
```

### Aliases
`aliases` is a special field in the top level map where user-defined types can be composed from the predefined types and their constraints. This field must be a map associating new type names to their type definitions. Type definitions can then use these aliases by wrapping them with `${...}`.

```
{
  "storage": {
    "aliases": {
      "version-str": {
        "type": "string",
        "pattern": "^(\\d+\\.)?(\\d+\\.)?(\\d+)$"
      }
    },
    "schema": {
      "name": "string",
      "version": "${version-str}"
    }
  }
}
```

### Ephemeral Data
Paths to ephemeral data can be marked as such with a `ephemeral: true` field. This is supported by any schema type and does not apply any constraint to the data itself. It is only used by snapd to know whether a custodian might want to store it externally.

```
{
  "schema": {
    "name": "string",
    "version": {
      "type": "string",
      "ephemeral": true
    }
  }
}
```

The `ephemeral` field defaults to `false`, if omitted.

### Secret data
*Note: secret data is only available from snapd 2.76+*

Data that should only be readable by admins should be marked with a `"visibility": "secret"` field. Snapd will filter out any data and its descendants marked as such when returning data requested by non-admins.

All schema types support secrets except for the following:
- No secrets may be defined inside alias types
- All top-level entries of an alternative definition must have uniform visibility (i.e. either all alternatives are secret or all alternatives are non-secret).

```
{
  "schema": {
    "name": "string",
    "password": {
      "type": "string",
      "visibility": "secret"
    }
  }
}
```
