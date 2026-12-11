/* config.ini reader - pure C so it can be tested on a PC. */
#pragma once
#include "render.h"
#include <stdio.h>
#include <stddef.h>

/* Reads "key=value" lines (# or ; start a comment) and applies them on top of *info.
 * Keys: cfw name holder year logo hold hold_key hold_timing bootloader memory firmware emmc sd output
 * 'output' goes to out_path. Problems (unknown key, bad value) are appended to log as text lines.
 * Returns the number of problems. */
int bsnx_config_apply(FILE *f, bsnx_info *info, char *out_path, size_t out_path_sz, char *log, size_t log_sz);

/* Text of the default config.ini that the app writes on first start. */
extern const char BSNX_DEFAULT_CONFIG[];
