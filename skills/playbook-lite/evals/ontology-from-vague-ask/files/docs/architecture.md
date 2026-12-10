# Architecture

shipcalc is a library called by the order service at checkout. It has three parts.

## Rates module

`shipcalc/rates.py`. Applies the pricing rules in order: free-shipping threshold, zone base rate, per-kilogram charge, heavy-parcel surcharge. It depends on the zone table.

## Zone table

`shipcalc/zones.py`. Maps a zone code (A to D) to a base rate. The values are set by Finance. Engineering does not choose them.

## Command line

`shipcalc/__main__.py`. A thin wrapper around the rates module, used by support staff to reproduce a quote.

## Vocabulary

- Zone: a delivery region code, A (local) to D (remote). Older tickets call this a "band".
- Threshold: the order subtotal at which shipping becomes free. Also called "free-ship limit".
- Heavy-parcel surcharge: a flat fee added above 20 kg. Support calls it the "bulky fee".
- Quote: one calculated shipping cost for one order.
