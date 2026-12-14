# Export schema

### `autopsy.json`

```json
{
  "episodes": [
    {
      "R": "number",
      "checks": [
        {
          "code": "string",
          "value": "boolean"
        }
      ],
      "days_to_expiry": "integer",
      "executable_h1": "number",
      "executable_h3": "number",
      "executable_h5": "null",
      "expiry_id": "string",
      "n_history": "integer",
      "optimistic_h1": "number",
      "optimistic_h3": "number",
      "optimistic_h5": "number",
      "pair": "string",
      "reasons": [
        {
          "code": "string",
          "value": "number",
          "window": "integer"
        }
      ],
      "rolling_mean": "number",
      "rolling_std": "number",
      "start_date": "string",
      "z": "number"
    }
  ],
  "generated_from_run": "string",
  "schema_version": "integer"
}
```

### `backtest.json`

```json
{
  "generated_from_run": "string",
  "placebo_report_rows": {
    "COMBINED (HEADLINE)": {
      "GOLDGUINEA/GOLDTEN": [
        "string"
      ],
      "GOLDPETAL/GOLDTEN": [
        "string"
      ]
    },
    "OCTOBER-NOVEMBER": {
      "GOLDGUINEA/GOLDTEN": [
        "string"
      ],
      "GOLDPETAL/GOLDTEN": [
        "string"
      ]
    },
    "SEPTEMBER": {
      "GOLDGUINEA/GOLDTEN": [
        "string"
      ],
      "GOLDPETAL/GOLDTEN": [
        "string"
      ]
    }
  },
  "primary_configuration_trades": [
    {
      "brokerage_model": "string",
      "entry_date": "string",
      "exit_date": "string",
      "expiry_id": "string",
      "fees": "number",
      "flag": "integer",
      "gross": "number",
      "horizon": "integer",
      "multiplier": "integer",
      "net": "number",
      "pair": "string",
      "signal_date": "string",
      "slippage": "number",
      "slippage_bps": "number",
      "view": "string"
    }
  ],
  "schema_version": "integer",
  "summaries": [
    {
      "breakeven_bps": "null",
      "brokerage_model": "string",
      "fees": "number",
      "gross": "number",
      "horizon": "integer",
      "ignored_overlaps": "integer",
      "max_drawdown": "number",
      "mean_net_per_trade": "number",
      "median_net_per_trade": "number",
      "net": "number",
      "pair": "string",
      "size": "integer",
      "skipped": "integer",
      "slippage_bps": "number",
      "trades": "integer",
      "view": "string",
      "win_rate": "number"
    }
  ],
  "views": [
    "string"
  ]
}
```

### `contracts.json`

```json
{
  "contracts": {
    "GOLD": {
      "lot_grams": "integer",
      "purity": "number",
      "quote_grams": "integer",
      "verified": "boolean"
    },
    "GOLDGUINEA": {
      "lot_grams": "integer",
      "purity": "number",
      "quote_grams": "integer",
      "verified": "boolean"
    },
    "GOLDM": {
      "lot_grams": "integer",
      "purity": "number",
      "quote_grams": "integer",
      "verified": "boolean"
    },
    "GOLDPETAL": {
      "lot_grams": "integer",
      "purity": "number",
      "quote_grams": "integer",
      "verified": "boolean"
    },
    "GOLDTEN": {
      "lot_grams": "integer",
      "purity": "number",
      "quote_grams": "integer",
      "verified": "boolean"
    }
  },
  "generated_from_run": "string",
  "schema_version": "integer"
}
```

### `edge_survival.json`

```json
{
  "generated_from_run": "string",
  "per_pair_view": [
    {
      "breakeven_bps": "null",
      "brokerage_model": "string",
      "fees": "number",
      "fees_per_trade": "number",
      "gross": "number",
      "gross_edge_per_trade": "number",
      "horizon": "integer",
      "net": "number",
      "net_per_trade": "number",
      "net_total": "number",
      "pair": "string",
      "size": "integer",
      "slippage_bps": "number",
      "trades": "integer",
      "view": "string"
    }
  ],
  "per_size": {
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|1|ats_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|1|ats_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|1|ats_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|1|ats_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|1|flat_20|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|1|flat_20|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|1|flat_20|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|1|flat_20|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|1|upstox_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|1|upstox_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|1|upstox_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|1|upstox_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|1|zerodha_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|1|zerodha_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|1|zerodha_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|1|zerodha_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|3|ats_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|3|ats_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|3|ats_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|3|ats_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|3|flat_20|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|3|flat_20|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|3|flat_20|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|3|flat_20|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|3|upstox_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|3|upstox_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|3|upstox_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|3|upstox_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|3|zerodha_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|3|zerodha_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|3|zerodha_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|3|zerodha_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|5|ats_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|5|ats_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|5|ats_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|5|ats_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|5|flat_20|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|5|flat_20|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|5|flat_20|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|5|flat_20|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|5|upstox_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|5|upstox_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|5|upstox_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|5|upstox_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|5|zerodha_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|5|zerodha_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|5|zerodha_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|COMBINED (HEADLINE)|5|zerodha_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|1|ats_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|1|ats_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|1|ats_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|1|ats_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|1|flat_20|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|1|flat_20|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|1|flat_20|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|1|flat_20|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|1|upstox_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|1|upstox_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|1|upstox_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|1|upstox_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|1|zerodha_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|1|zerodha_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|1|zerodha_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|1|zerodha_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|3|ats_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|3|ats_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|3|ats_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|3|ats_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|3|flat_20|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|3|flat_20|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|3|flat_20|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|3|flat_20|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|3|upstox_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|3|upstox_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|3|upstox_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|3|upstox_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|3|zerodha_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|3|zerodha_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|3|zerodha_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|3|zerodha_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|5|ats_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|5|ats_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|5|ats_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|5|ats_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|5|flat_20|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|5|flat_20|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|5|flat_20|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|5|flat_20|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|5|upstox_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|5|upstox_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|5|upstox_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|5|upstox_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|5|zerodha_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|5|zerodha_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|5|zerodha_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|OCTOBER-NOVEMBER|5|zerodha_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|1|ats_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|1|ats_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|1|ats_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|1|ats_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|1|flat_20|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|1|flat_20|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|1|flat_20|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|1|flat_20|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|1|upstox_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|1|upstox_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|1|upstox_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|1|upstox_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|1|zerodha_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|1|zerodha_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|1|zerodha_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|1|zerodha_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|3|ats_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|3|ats_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|3|ats_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|3|ats_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|3|flat_20|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|3|flat_20|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|3|flat_20|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|3|flat_20|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|3|upstox_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|3|upstox_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|3|upstox_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|3|upstox_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|3|zerodha_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|3|zerodha_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|3|zerodha_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|3|zerodha_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|5|ats_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|5|ats_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|5|ats_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|5|ats_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|5|flat_20|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|5|flat_20|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|5|flat_20|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|5|flat_20|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|5|upstox_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|5|upstox_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|5|upstox_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|5|upstox_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|5|zerodha_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|5|zerodha_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|5|zerodha_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDGUINEA/GOLDTEN|SEPTEMBER|5|zerodha_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|1|ats_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|1|ats_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|1|ats_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|1|ats_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|1|flat_20|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|1|flat_20|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|1|flat_20|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|1|flat_20|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|1|upstox_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|1|upstox_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|1|upstox_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|1|upstox_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|1|zerodha_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|1|zerodha_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|1|zerodha_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|1|zerodha_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|3|ats_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|3|ats_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|3|ats_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|3|ats_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|3|flat_20|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|3|flat_20|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|3|flat_20|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|3|flat_20|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|3|upstox_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|3|upstox_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|3|upstox_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|3|upstox_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|3|zerodha_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|3|zerodha_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|3|zerodha_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|3|zerodha_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|5|ats_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|5|ats_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|5|ats_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|5|ats_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|5|flat_20|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|5|flat_20|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|5|flat_20|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|5|flat_20|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|5|upstox_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|5|upstox_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|5|upstox_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|5|upstox_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|5|zerodha_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|5|zerodha_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|5|zerodha_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|COMBINED (HEADLINE)|5|zerodha_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|1|ats_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|1|ats_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|1|ats_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|1|ats_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|1|flat_20|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|1|flat_20|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|1|flat_20|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|1|flat_20|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|1|upstox_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|1|upstox_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|1|upstox_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|1|upstox_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|1|zerodha_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|1|zerodha_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|1|zerodha_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|1|zerodha_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|3|ats_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|3|ats_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|3|ats_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|3|ats_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|3|flat_20|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|3|flat_20|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|3|flat_20|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|3|flat_20|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|3|upstox_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|3|upstox_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|3|upstox_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|3|upstox_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|3|zerodha_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|3|zerodha_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|3|zerodha_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|3|zerodha_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|5|ats_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|5|ats_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|5|ats_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|5|ats_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|5|flat_20|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|5|flat_20|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|5|flat_20|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|5|flat_20|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|5|upstox_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|5|upstox_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|5|upstox_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|5|upstox_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|5|zerodha_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|5|zerodha_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|5|zerodha_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|OCTOBER-NOVEMBER|5|zerodha_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|1|ats_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|1|ats_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|1|ats_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|1|ats_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|1|flat_20|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|1|flat_20|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|1|flat_20|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|1|flat_20|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|1|upstox_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|1|upstox_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|1|upstox_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|1|upstox_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|1|zerodha_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|1|zerodha_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|1|zerodha_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|1|zerodha_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|3|ats_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|3|ats_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|3|ats_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|3|ats_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|3|flat_20|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|3|flat_20|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|3|flat_20|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|3|flat_20|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|3|upstox_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|3|upstox_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|3|upstox_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|3|upstox_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|3|zerodha_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|3|zerodha_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|3|zerodha_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|3|zerodha_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|5|ats_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|5|ats_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|5|ats_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|5|ats_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|5|flat_20|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|5|flat_20|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|5|flat_20|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|5|flat_20|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|5|upstox_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|5|upstox_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|5|upstox_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|5|upstox_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|5|zerodha_style|0.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|5|zerodha_style|10.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|5|zerodha_style|2.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    },
    "GOLDPETAL/GOLDTEN|SEPTEMBER|5|zerodha_style|5.0": {
      "1": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "20": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      },
      "5": {
        "breakeven_bps": "null",
        "fees": "number",
        "fees_per_trade": "number",
        "gross": "number",
        "gross_edge_per_trade": "number",
        "net": "number",
        "net_per_trade": "number",
        "net_total": "number",
        "trades": "integer"
      }
    }
  },
  "schema_version": "integer"
}
```

### `final_test.json`

```json
{
  "flagged_episodes": "integer",
  "generated_from_run": "string",
  "process_note": "string",
  "reconciliation": "string",
  "schema_version": "integer",
  "sealed_sessions": "integer",
  "status": "string",
  "trades": "integer"
}
```

### `findings.json`

```json
{
  "generated_from_run": "string",
  "headline_template": [
    {
      "config": {
        "horizon": "integer",
        "model": "string",
        "size": "integer",
        "slippage_bps": "integer",
        "view": "string"
      },
      "fees": "number",
      "fees_per_trade": "number",
      "gross": "number",
      "gross_per_trade": "number",
      "net": "number",
      "net_per_trade": "number",
      "pair": "string",
      "trades": "integer"
    }
  ],
  "schema_version": "integer",
  "search_status": "string",
  "variant_2_gate": "string"
}
```

### `lifecycle.json`

```json
{
  "contracts": [
    {
      "expiry_id": "string",
      "sessions": [
        {
          "date": "string",
          "days_to_expiry": "integer",
          "ghost": "boolean",
          "in_delivery_window": "boolean",
          "liquidity_bucket": "string",
          "sessions_to_expiry": "integer",
          "traded": "boolean"
        }
      ],
      "summary": {
        "first_traded_session": "string",
        "last_traded_session": "string",
        "symbol": "string",
        "traded_session_count": "integer"
      },
      "symbol": "string"
    }
  ],
  "generated_from_run": "string",
  "schema_version": "integer"
}
```

### `meta.json`

```json
{
  "costs_retrieved": "string",
  "costs_sources": [
    "string"
  ],
  "development_period": {
    "end": "string",
    "start": "string"
  },
  "disclaimers": [
    "string"
  ],
  "generated_from_run": "string",
  "mode": "string",
  "schema_version": "integer",
  "sealed_data_policy": "string",
  "step_statuses": [
    {
      "reason": "string",
      "status": "string",
      "step": "string"
    }
  ]
}
```

### `pairs/GOLDGUINEA_GOLDTEN.json`

```json
{
  "generated_from_run": "string",
  "pair": "string",
  "schema_version": "integer",
  "series": [
    {
      "expiry_id": "string",
      "observations": [
        {
          "R": "number",
          "date": "string",
          "days_to_expiry": "integer",
          "flag": "null",
          "in_delivery_window": "boolean",
          "liquidity_bucket_a": "string",
          "liquidity_bucket_b": "string",
          "rolling_mean": "null",
          "rolling_std": "null",
          "status": "string",
          "z": "null"
        }
      ]
    }
  ]
}
```

### `pairs/GOLDPETAL_GOLDTEN.json`

```json
{
  "generated_from_run": "string",
  "pair": "string",
  "schema_version": "integer",
  "series": [
    {
      "expiry_id": "string",
      "observations": [
        {
          "R": "number",
          "date": "string",
          "days_to_expiry": "integer",
          "flag": "null",
          "in_delivery_window": "boolean",
          "liquidity_bucket_a": "string",
          "liquidity_bucket_b": "string",
          "rolling_mean": "null",
          "rolling_std": "null",
          "status": "string",
          "z": "null"
        }
      ]
    }
  ]
}
```

### `research.json`

```json
{
  "decision_rule": [
    "string"
  ],
  "generated_from_run": "string",
  "noise_stationarity_and_outlier_rows": [
    "string"
  ],
  "schema_version": "integer",
  "variant_2_gate": [
    "string"
  ],
  "variants_tried": "string"
}
```
