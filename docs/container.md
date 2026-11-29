# Dependency Injection Best Practices

The `imagewriter.container` module exports a class `Container`, which is a [dependency-injector](https://pypi.org/project/dependency-injector/) container class. This is used to construct instances of common objects through [dependency injection](https://en.wikipedia.org/wiki/Dependency_injection).

This document intends to document the overall dependency graph, the challenges it introduces, and best practices for managing dependencies in a sensible manner.

## Dependency Graph

The class relationships in this package are complex, creating a number of challenges which are addressed through diligent use of dependency injection:

```mermaid
flowchart TD
    Settings --> SoftwareSwitches
    Settings --> DIPSwitches
    SoftwareSwitches --> DIPSwitches

    Connection --> Settings
    Connection --> Serial
    RichTextBuilder --> Settings
    DocumentRenderer --> Settings
    PandocRenderer --> Settings
    Serial --> DIPSwitches

    style Settings fill:#A2CAE6
    style SoftwareSwitches fill:#5ABDD3
    style DIPSwitches fill:#2C8FA5
    style Connection fill:#E1F0C7
    style Serial fill:#BADD7E
    style RichTextBuilder fill:#D996D3
    style DocumentRenderer fill:#D996D3
    style PandocRenderer fill:#D996D3
```

## Constructing `Settings`

`SoftwareSwitches` depends on `DIPSwitches` because a number of software switches have defaults on printer boot based on DIP switch settings. `Settings` also depends on `DIPSwitches` because some settings *not* controlled by software switches also have defaults based on DIP switches.

Because of this relationship, in order to have settings consistently aligned with DIP switch settings, both `SoftwareSwitches` and `Settings` should have the same instance of `DIPSwitches` passed to them. Otherwise, there may be drift.

**Therefore:** Prefer to construct `Settings` using a container, overriding `dip_switches` if necessary:

```python
container = Container()

dip_switches = DIPSwitches(
    {
        DIPSwitch["1-1"],
        DIPSwitch["1-2"],
        DIPSwitch["1-6"],
        DIPSwitch["2-1"],
        DIPSwitch["2-2"],
    }
)

with container.dip_switches.override(dip_switches):
    settings = container.settings()
```

## Constructing Downtream Depenendencies

A number of dependencies in turn depend on `Settings` and related objects. For instance, `Connection` depends directly on `Settings`, and indirectly on `DIPSwitches` through `Serial`. The builder classes also depend on `Settings`, which may be used concurrently in certain instances.

At any given point in time, all of these classes may need to reference the same shared settings. It is possible to mutate a `settings` instance attached to a class, and update the settings "globally", potentially using `Settings.apply`. This is brittle, however, as a `settings` attribute may be replaced with a new object if the developer isn't careful.

**Therefore:** Override `settings` when constructing downstream classes:

```python
container = Container()

settings = container.settings()

with container.settings.override(
    Settings.replace(settings, quality=Quality.NEAR_LETTER_QUALITY)
):
    # These instances have shared settings
    connection = container.connection()
    builder = container.rich_text_builder()
```

Alternately, one of the classes may expect different settings from the others - for example, `TestPage` may print at near letter quality, though the global settings are for draft quality. It is possible to replace an individual settings instance with `self.settings = Settings.replace(self.settings)`. But adopting this as common practice is what makes managing shared settings though `Settings.apply` so brittle.

**Therefore:** Override `settings` when constructing dependencies using a non-shared override:

```python
container = Container()

settings = container.settings()
builder_a = container.rich_text_builder()

with container.settings.override(
    Settings.replace(settings, quality=Quality.NEAR_LETTER_QUALITY)
):
    # builder_b has different settings than builder_a
    builder_b = container.rich_text_builder()
```

## On Singletons

The `dependency-injector` framework supports singletons. This is superficially appealing. For instance, it seems desirable to have the serial connection be a persistent singleton across uses.

However, if dependencies are created as singletons, then properties on that singleton would need to be mutated whenever a downstream dependency changes. While nominally supported by `dependency-injector`, this logic becomes complicated very quickly.

We avoid these issues by following a few practices:

1. Do not create singleton dependencies
2. Use `Resource` providers to safely tear down stateful objects
3. Create stateful objects at the point of use, allowing them to clean up through garbage collection
