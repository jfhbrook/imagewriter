# Configuration

The `imagewriter` library loads and writes configuration to and from a YAML file. This document describes where that file lives, what's in it, and how certain types of values are specified.

## File Location

This software chooses the file location based on the following logic:

- If the `IMAGEWRITER_CONFIG` environment variable is defined,
use that path
- Return the first of the following paths that exists:
  - `~/.config/imagewriter/config.{yaml|yml}`
  - `/etc/imagewriter/config.{yaml|yml}`
- Otherwise, return `~/.config/imagewriter/config.yaml`

It then attempts to load a YAML file, and returns a default configuration if that file doesn't exist yet.

## Available Options

The following table details the available options, their types, and their hardware and software defaults.

| Key                      | Type             | Hardware Default     | Software Default          | Description                                                        |
|--------------------------|------------------|----------------------|---------------------------|--------------------------------------------------------------------|
| port                     | `str`            | -                    | Dynamically selected      | The serial port                                                    |
| dip_switches             | `list[str]`      | See below            | American factory defaults | A list of "on" DIP switches                                        |
| include_eighth_data_bit  | `bool`           | Ignored              | Included                  | Whether or not to respect the eighth data bit                      |
| language                 | `Language`       | As per DIP switches  | -                         | The font language (see below)                                      |
| software_select_response | `bool`           | Disabled             | -                         | Whether or not the software "select" command is respected          |
| lf_when_line_full        | `bool`           | False                | True                      | Whether or not to insert a line feed when the current line is full |
| print_commands           | `list[str]`      | `["CR", "LF", "FF"]` | `["CR", "LF", "FF"]`      | Command characters which trigger printing                          |
| auto_lf_after_cr         | `bool`           | As per DIP switches  | False                     | Whether or not to insert line feeds after carriage returns         |
| slashed_zero             | `bool`           | False                | -                         | Whether or not zeroes are printed with a slash                     |
| perforation_skip         | `bool`           | As per DIP switch    | True                      | Whether or not to skip perforations in tracked paper               |
| left_margin              | `Distance`       | 0 in                 | -                         | The size of the left margin                                        |
| page_length              | `Distance`       | As per DIP switch    | -                         | The length of the page (11 in or 12 in)                            |
| pitch                    | `Pitch`          | As per DIP switch    | -                         | The printer font's pitch                                           |
| tab_stops                | `list[Distance]` | `[]`                 | `[]`                      | Positions of tab stops                                             |
| distance_between_lines   | `Distance`       | See lines per inch   | -                         | Distance between lines                                             |
| lines per inch           | `int`            | 6                    | -                         | Lines per inch (6 or 8)                                            |
| cr_insertion             | `bool`           | Enabled              | -                         | Whether or not to insert carriage returns before line feeds        |
| paper_out_sensor         | `bool`           | On                   | -                         | Whether or not the "paper out" sensor is enabled                   |
| quality                  | `Quality`        | Draft                | NLQ                       | The print quality                                                  |
| emoji_codes              | `bool`           | -                    | True                      | Whether or not to respect emoji codes                              |

## Hardware and Software Defaults

The ImageWriter II powers on with certain hardware defaults. Some of these defaults are based on the hardware DIP switch settings (see below), while others always start at a certain configuration. However, a number of these defaults are either inconvenient or undesirable when used with modern devices. Yet other settings are only relevant to the software itself, particularly emoji code support.

This driver stack handles this by including the capability of writing all settings to the ImageWriter II at once, with a convention of doing so at the start of any print job. This means that a number of hardware defaults are overridden in default settings. But it also means that the printer's state is not guaranteed to match those settings at any given time.

## Serial Port

The port is the serial port the ImageWriter II is connected to. By default, we fetch serial ports on the device and select the last one in the list. This typically corresponds to the most recently loaded serial device on the host, and is often correct when the serial device is a USB device plugged into a laptop, or if the device is the standard serial port on a PC.

## DIP Switches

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

### Serial Protocol

Generally speaking, the serial protocol should be set to "Hardware handshake". For more information, see [connection documentation](./connection.md).

## Including the Eighth Data Bit

The ImageWriter II, by default, only respects the first 7 bits of each byte, stripping the value of the top bit to 0. This may be overridden with a command.

Standard ASCII characters - points 32-126 - all fit within the first 7 bits (values 0-127). This range is referred to as "low ASCII" by the ImageWriter II documentation. Characters in the upper bit range (values 127-255) include points corresponding to standard ASCII plus 128 - points 160-239 - and are referred to as "high ASCII".

In 7-bit mode, the ImageWriter II includes commands which trigger modes which "map" low ASCII to high ASCII by adding 128 to the point. These modes are, for instance, used with printing MouseText and custom characters.

Historically, serial TTY connections would often send and respect only 7-bit ASCII, intentionally reserving the 8th bit for parity checks. This was a desirable trade-off when these remote serial connections could expect high line noise. The ImageWriter does not have this line noise problem. However, many environments, such as [AppleSoft BASIC](https://en.wikipedia.org/wiki/Applesoft_BASIC), inherit from this legacy and do not support sending the full 8 bits.

Modern software has universally stepped away from that legacy and respects the full 8 bits. While this driver stack does support 7-bit transmission, including mapping modes, it is generally desirable to switch the printer to include the 8th bit after powering it on.

## Distances

A number of configuration settings are for distances in units. These are specified as a string containing an integer or float, followed by a unit name. In other words, roughly the following in BNF:

```
<number> ::= <float> | <int>
<unit> ::= "in" | "cm" | "mm" | "pt" | "p"
<distance> ::= <number> " " <unit>
```

Examples include `11 in`, `0.5 in`, `72 pt` and `3 p`.

Unit names are as follows:

| Name | Unit                                                      |
|------|-----------------------------------------------------------|
| in   | inch                                                      |
| cm   | centimeter                                                |
| mm   | millimeter                                                |
| pt   | [point](https://en.wikipedia.org/wiki/Point_(typography)) |
| p    | [pica](https://en.wikipedia.org/wiki/Pica_(unit))         |

## Languages

The ImageWriter II supports text localization with "languages" that swap out some ASCII characters with other glyphs. For example, the `British` setting swaps the `#` character with a `£` character. It is through this mechanism that the printer supports common non-ASCII characters.

This driver stack will dynamically switch the language to access characters included in a given language; therefore, it is typically unnecessary to change this setting. That said, the language may be set to the following names:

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

For more information on supported character sets, see [the ImageWriter II Technical Reference Manual](./imagewriter-ii-technical-reference-manual.pdf).

## Pitch

The ImageWriter II supports variations of its standard font called "pitches". This largely concerns the width of characters and spacing between characters. Most pitches are monospace; however, two proportional fonts are supported.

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

It is easiest to understand the differences between these pitches by printing a test page and inspecting the results. However, for technical details, see [the ImageWriter II Technical Reference Manual](./imagewriter-ii-technical-reference-manual.pdf).

## Print Quality

The ImageWriter II supports three print qualities, from worst to best:

| Name           |
|----------------|
| Draft          |
| Correspondence |
| NLQ            |

"NLQ" stands for "near letter quality". The trade-off is that higher qualities look darker and more crisp, but take longer to print (due to overstriking) and use the ribbon more quickly.

The ImageWriter II's hardware default is Draft quality. However, the printer driver stack defaults to NLQ.

## Print Commands

The ImageWriter II collects received information in a print buffer. That buffer is relatively small - 2Kb by default, and 32K with a memory expansion. If this buffer fills up, the ImageWriter II can no longer receive data, and typically needs to be reset.

This print buffer is written to paper when [the host has de-asserted RTS](./connection.md) and the printer has received one of its respected "print commands". Valid print commands are the following:

| Name | Description     | Character |
|------|-----------------|-----------|
| CR   | Carriage return | `\r`'     |
| LF   | Line feed       | `\n`      |
| FF   | Form feed       | CTRL-L    |

There are two settings for which print commands are respected: "CR only" and "CR, LF and FF".

In "CR only" mode, the ImageWriter II will only print if it receives a carriage return (`\r`), with line feeds and form feeds being ignored. Frankly, I do not know why this setting exists.

The default setting is "CR, LF and FF". In this mode, the ImageWriter II will print if it receives a carrage return (`\r`), line feeds (typically `\n`) and form feeds (`CTRL-L`). This is the hardware default, and typically the desirable setting.

While this setting is represented in-software as an enum, configured print commands are formatted as a list for readability. This means that there are only two valid sets of elements within a given list:

* `["CR"]`
* `["CR", "LF", "FF"]`

## Emoji Codes

This software supports detecting Slack style emoji codes in text sent to the printer, and converting it into non-ASCII characters, typically from the MouseText character set. For example, `:white_check_mark:` will be converted into a MouseText character that is spiritually similar to the "✅" emoji.

This mode is currently enabled by default, but may be disabled in the configuration.

## Example

The full format looks like this:

```yaml
port: /dev/ttyS0
include_eighth_data_bit: true
dip_switches:
- 1-6
- 2-1
- 2-2
language: American
software_select_response: true
lf_when_line_full: true
print_commands: ["CR", "LF", "FF"]
auto_lf_after_cr: true
slashed_zero: true
perforation_skip: true
left_margin: "1 in"
page_length: "11 in"
pitch: Ultracondensed
tab_stops:
- "0.5 in"
- "1 in"
lines_per_inch: 6
cr_insertion: true
paper_out_sensor: true
quality: NLQ
emoji_codes: true
```
