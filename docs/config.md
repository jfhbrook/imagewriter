# Configuration

The `imagewriter` library loads and writes configuration to and from a YAML file. This document describes where that file lives, what's in it, and how certain types of values are specified.

## File Location

It chooses the file location based on the following logic:

- If the `IMAGEWRITER_CONFIG` environment variable is defined,
use that path
- Check for `~/.config/imagewriter/config.{yaml|yml}`
- Check for `/etc/imagewriter/config.{yaml|yml}`
- Return `~/.config/imagewriter/config.yaml`

It then attempts to load a YAML file, and returns a default configuration if that file doesn't exist yet.

## Example

The full format looks like this:

```yaml
port: /dev/ttyS0
dip_switches:
- 1-6
- 2-1
- 2-2
left_margin: "1 in"
page_length: "11 in"
pitch: Ultracondensed
tab_stops:
- "0.5 in"
- "1 in"
cr_insertion: false
paper_out_sensor: true
quality: NLQ
emoji_codes: true
language: American
lf_when_line_full: true
auto_lf_after_cr: true
perforation_skip: true
print_commands: ["CR", "LF", "FF"]
software_select_response: false
include_eighth_data_bit: true
```

## Your Options

| Key                      | Type             | Description                                                        |
|--------------------------|------------------|--------------------------------------------------------------------|
| port                     | `str`            | The serial port                                                    |
| dip_switches             | `list[str]`      | A list of "on" DIP switches (see below)                            |
| left_margin              | `Distance`       | The size of the left margin                                        |
| page_length              | `Distance`       | The length of the page (11 in or 12 in)                            |
| pitch                    | `Pitch`          | The printer font's pitch (see below)                               |
| tab_stops                | `list[Distance]` | Positions of tab stops                                             |
| cr_insertion             | `bool`           | Whether or not to insert carriage returns before line feeds        |
| paper_out_sensor         | `bool`           | Whether or not the "paper out" sensor is enabled                   |
| quality                  | `Quality`        | The print quality (see below)                                      |
| emoji_codes              | `bool`           | Whether or not to respect Slack style emoji codes in text          |
| language                 | `Language`       | The font language (see below)                                      |
| lf_when_line_full        | `bool`           | Whether or not to insert a line feed when the current line is full |
| auto_lf_after_cr         | `bool`           | Whether or not to insert line feeds after carriage returns         |
| perforation_skip         | `bool`           | Whether or not to skip perforations in tracked paper               |
| print_commands           | `list[str]`      | Command characters which trigger printing (see below)              |
| software_select_response | `bool`           | Whether or not the software "select" command is respected          |
| include_eighth_data_bit  | `bool`           | Whether or not to respect the eighth data bit (see below)          |

## On The Eighth Data Bit

The ImageWriter II supports only respecting the first seven bits of each byte. Standard "low" ASCII fits within the first seven bits, meaning that standard text is fully supported in 7-bit mode. This mode is meant to support legacy environments, such as AppleSoft BASIC, which do not support sending a full 8 bits. Modern computers do not have this kind of limitation. Therefore, this setting should virtually always be `True` and set in software prior to sending commands.

## Specifying DIP Switches

The ImageWriter has a bank of physical DIP switches which configure settings on the printer once booted. Most of these settings can be overridden by commands once started (the main exceptions being the baud rate and serial protocol mode). The DIP switch settings are used to calculate default settings when they're not otherwise configured.

To specify DIP switch settings, list switches that are in the "on" position based on their *position* names, rather than their function. This is so DIP switches can be read off the physical switch banks while entered in the fole.

Valid switch names are:

| Name | Function                                  | When On  | When Off           | Default |
|------|-------------------------------------------|----------|--------------------|---------|
| 1-1  | Language 1                                | -        | -                  | Off     |
| 1-2  | Language 2                                | _        | -                  | Off     |
| 1-3  | Language 3                                | -        | -                  | Off     |
| 1-4  | Form length                               | 12in     | 11 in              | Off     |
| 1-5  | Perforation skip                          | Enabled  | Disabled           | Off     |
| 1-6  | Pitch 1                                   | -        | -                  | **On**  |
| 1-7  | Pitch 2                                   | -        | -                  | Off     |
| 1-8  | Automatic line feed after carriage return | Enabled  | Disabled           | Off     |
| 2-1  | Baud rate 1                               | -        | -                  | **On**  |
| 2-2  | Baud rate 2                               | -        | -                  | **On**  |
| 2-3  | Serial Protocol                           | XON/XOFF | Hardware Handshake | Off     |
| 2-4  | Option card                               | -        | -                  | Off     |

### Language

The language on printer start is set through the following combinations of its three switches:

| 1-1    | 1-2    | 1-3    | Language |
|--------|--------|--------|----------|
| off    | off    | off    | American |
| **on** | off    | off    | Italian  |
| off    | **on** | off    | Danish   |
| **on** | **on** | off    | British  |
| off    | off    | **on** | German   |
| **on** | off    | **on** | Swedish  |
| off    | **on** | **on** | French   |
| **on** | **on** | **on** | Spanish  |

This language can be changed after start time through software settings. The default language from the factory in America is **American**.

### Pitch

The pitch on printer start is set through the following combinations of its two switches:

| 1-6    | 1-7    | Pitch                |
|--------|--------|----------------------|
| off    | off    | Pica                 |
| **on** | off    | Elite                |
| off    | **on** | Ultracondensed       |
| **on** | **on** | Elite (Proportional) |

The pitch can be changed after start time through software settings. The default pitch from the factory in America is **Elite**.

### Baud Rate

The baud rate is set through the following comations of its two switches:


| 2-1    | 2-2    | Baud Rate |
|--------|--------|-----------|
| off    | off    |  300 bps  |
| **on** | off    | 1200 bps  |
| off    | **on** | 2400 bps  |
| **on** | **on** | 9600 bps  |

The baud rate is static after start time. The default baud rate is **9600 bps**.

In the modern day, this should virtually always be set to 9600 bps. Lower baud rates are to accommodate slower machines which can't keep up with 9600 bps connections. To modern devices, 9600 bps is the bare minimum, with many devices supporting 19200 bps or even 115200 bps.

## Specifying Pitch, Quality and Language

Pitch may be set to the following names:

| Name                 |
|----------------------|
| Extended             |
| Pica                 |
| Elite                |
| Semicondensed        |
| Condensed            |
| Ultracondensed       |
| Pica (Proportional)  |
| Elite (Proportional) |

Quality may be set to the following names:

| Name           |
|----------------|
| Draft          |
| Correspondence |
| NLQ            |

Language may be set to the following names:

| Name     |
|----------|
| American |
| British  |
| German   |
| French   |
| Swedish  |
| Italian  |
| Spanish  |
| Danish   |

## Specifying Distances

A number of configuration settings are for distances in units. These are specified as a string containing an integer or float, followed by a unit name. In other words, roughly the following in BNF:

```
<number> ::= <float> | <int>
<unit> ::= "in" | "cm" | "mm" | "pt" | "p"
<distance> ::= <number> " " <unit>
```

Examples include `11 in`, `0.5 in`, `72 pt` and `3 p`.

Unit names are as follows:

| Name | Unit                                                      |
| in   | inch                                                      |
| cm   | centimeter                                                |
| mm   | millimeter                                                |
| pt   | [point](https://en.wikipedia.org/wiki/Point_(typography)) |
| p    | [pica](https://en.wikipedia.org/wiki/Pica_(unit))         |

## Specifying Print Commands

Print commands are formatted as a list for readability. However, the ImageWriter only supports two settings:

* `["CR"]`
* `["CR", "LF", "FF"]`

where the values correspond to the following:

| Name | Description     | Character |
|------|-----------------|-----------|
| CR   | Carriage return | `\r`'     |
| LF   | Line feed       | `\n`      |
| FF   | Form feed       | CTRL-L    |
