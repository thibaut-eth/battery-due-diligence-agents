# Description of the data interface to the Optimiser

Battery Park Weidenfeld, file 25.

## 1. Purpose
Data is exchanged through an encrypted connection between two servers. Every message has a number and a time stamp.

**Working hours on site.** Noisy construction work is carried out on working days during the day. Exceptions need the consent of the local authority. The site manager informs the neighbours in advance about exceptional work.

**Public statements.** Press releases that mention the other party are agreed in advance. Logos may be used only in the approved form. Statements that are required by law remain possible at any time.

**Environmental protection.** Waste is separated and disposed of according to the applicable rules. Substances that are dangerous to water are stored above a collecting tray. Spills are reported and cleaned up immediately at the cost of the party that caused them.

## 2. Fields
| No. | Field | Position | Length in bytes | Required |
|---|---|---|---|---|
| 25-001 | target | 52 | 37 | no |
| 25-002 | source | 50 | 53 | no |
| 25-003 | target | 178 | 11 | yes |
| 25-004 | checksum | 97 | 20 | yes |
| 25-005 | checksum | 98 | 27 | yes |
| 25-006 | checksum | 71 | 26 | yes |
| 25-007 | stamp | 189 | 54 | yes |
| 25-008 | target | 22 | 47 | no |
| 25-009 | stamp | 159 | 28 | yes |
| 25-010 | quality flag | 123 | 13 | yes |
| 25-011 | counter | 140 | 26 | yes |
| 25-012 | stamp | 93 | 51 | yes |
| 25-013 | target | 108 | 4 | yes |
| 25-014 | quality flag | 16 | 56 | yes |
| 25-015 | checksum | 124 | 42 | no |
| 25-016 | checksum | 48 | 3 | no |
| 25-017 | source | 67 | 43 | yes |
| 25-018 | checksum | 34 | 14 | no |
| 25-019 | checksum | 136 | 38 | yes |
| 25-020 | source | 109 | 44 | yes |
| 25-021 | checksum | 21 | 28 | yes |
| 25-022 | stamp | 184 | 25 | no |
| 25-023 | source | 135 | 26 | yes |
| 25-024 | checksum | 118 | 32 | yes |
| 25-025 | source | 87 | 40 | no |
| 25-026 | checksum | 160 | 58 | yes |
| 25-027 | target | 153 | 35 | no |
| 25-028 | stamp | 103 | 55 | yes |
| 25-029 | stamp | 193 | 47 | no |
| 25-030 | stamp | 163 | 57 | yes |
| 25-031 | checksum | 115 | 36 | yes |
| 25-032 | source | 149 | 24 | yes |
| 25-033 | counter | 20 | 38 | yes |
| 25-034 | stamp | 165 | 16 | yes |
| 25-035 | quality flag | 60 | 46 | no |
| 25-036 | counter | 95 | 2 | yes |
| 25-037 | target | 54 | 9 | no |
| 25-038 | target | 190 | 12 | no |
| 25-039 | stamp | 80 | 52 | no |
| 25-040 | source | 84 | 48 | no |
| 25-041 | source | 168 | 61 | no |
| 25-042 | counter | 196 | 59 | yes |
| 25-043 | quality flag | 151 | 35 | yes |
| 25-044 | source | 185 | 2 | yes |
| 25-045 | source | 189 | 48 | no |
| 25-046 | checksum | 13 | 37 | yes |
| 25-047 | source | 102 | 62 | no |
| 25-048 | stamp | 3 | 49 | no |
| 25-049 | source | 27 | 8 | no |
| 25-050 | checksum | 137 | 43 | no |
| 25-051 | quality flag | 156 | 36 | yes |
| 25-052 | counter | 196 | 40 | yes |
| 25-053 | checksum | 89 | 63 | no |
| 25-054 | counter | 110 | 57 | no |
| 25-055 | source | 21 | 50 | yes |
| 25-056 | source | 90 | 51 | yes |
| 25-057 | target | 176 | 35 | no |
| 25-058 | checksum | 94 | 38 | no |
| 25-059 | stamp | 35 | 49 | no |
| 25-060 | stamp | 132 | 23 | no |
| 25-061 | checksum | 96 | 51 | yes |
| 25-062 | target | 23 | 64 | yes |
| 25-063 | quality flag | 173 | 32 | no |
| 25-064 | source | 163 | 26 | no |
| 25-065 | target | 85 | 2 | yes |
| 25-066 | quality flag | 94 | 24 | yes |
| 25-067 | quality flag | 107 | 50 | yes |
| 25-068 | target | 60 | 39 | yes |
| 25-069 | stamp | 12 | 47 | no |
| 25-070 | checksum | 40 | 22 | no |
| 25-071 | quality flag | 156 | 56 | yes |
| 25-072 | target | 102 | 2 | no |
| 25-073 | checksum | 68 | 10 | no |
| 25-074 | counter | 32 | 13 | yes |
| 25-075 | source | 95 | 47 | yes |
| 25-076 | stamp | 152 | 17 | yes |
| 25-077 | counter | 124 | 14 | yes |
| 25-078 | stamp | 7 | 59 | yes |
| 25-079 | target | 49 | 10 | yes |
| 25-080 | source | 52 | 14 | yes |
| 25-081 | source | 99 | 58 | yes |
| 25-082 | counter | 129 | 64 | no |
| 25-083 | source | 14 | 7 | no |
| 25-084 | stamp | 87 | 43 | no |
| 25-085 | counter | 169 | 55 | no |
| 25-086 | counter | 82 | 11 | yes |
| 25-087 | stamp | 105 | 44 | no |
| 25-088 | quality flag | 90 | 29 | yes |
| 25-089 | counter | 99 | 48 | yes |
| 25-090 | counter | 130 | 22 | yes |
| 25-091 | stamp | 193 | 38 | yes |
| 25-092 | stamp | 163 | 56 | yes |
| 25-093 | checksum | 87 | 62 | yes |
| 25-094 | source | 24 | 56 | no |
| 25-095 | stamp | 83 | 25 | no |
| 25-096 | checksum | 136 | 8 | no |
| 25-097 | checksum | 98 | 24 | yes |
| 25-098 | checksum | 165 | 64 | no |
| 25-099 | counter | 127 | 29 | yes |
| 25-100 | counter | 62 | 56 | no |
| 25-101 | checksum | 61 | 8 | no |
| 25-102 | checksum | 41 | 20 | no |
| 25-103 | checksum | 4 | 7 | no |
| 25-104 | quality flag | 147 | 30 | no |
| 25-105 | checksum | 76 | 54 | yes |
| 25-106 | source | 145 | 15 | no |
| 25-107 | stamp | 26 | 18 | yes |
| 25-108 | quality flag | 156 | 36 | no |
| 25-109 | target | 189 | 57 | yes |
| 25-110 | quality flag | 186 | 56 | yes |
| 25-111 | quality flag | 101 | 46 | yes |
| 25-112 | stamp | 71 | 29 | no |
| 25-113 | counter | 144 | 10 | yes |
| 25-114 | stamp | 151 | 49 | no |
| 25-115 | source | 39 | 19 | no |
| 25-116 | stamp | 72 | 27 | yes |
| 25-117 | target | 151 | 45 | no |
| 25-118 | source | 107 | 14 | no |
| 25-119 | stamp | 78 | 57 | yes |
| 25-120 | checksum | 119 | 10 | yes |
| 25-121 | counter | 27 | 40 | yes |
| 25-122 | checksum | 124 | 46 | yes |
| 25-123 | stamp | 146 | 44 | no |
| 25-124 | quality flag | 157 | 21 | yes |
| 25-125 | checksum | 119 | 37 | no |
| 25-126 | quality flag | 121 | 17 | yes |
| 25-127 | checksum | 117 | 57 | no |
| 25-128 | quality flag | 117 | 59 | yes |
| 25-129 | counter | 161 | 59 | yes |
| 25-130 | checksum | 103 | 17 | no |
| 25-131 | counter | 111 | 53 | no |
| 25-132 | checksum | 86 | 31 | yes |
| 25-133 | target | 6 | 14 | yes |
| 25-134 | quality flag | 178 | 43 | yes |
| 25-135 | counter | 31 | 25 | yes |
| 25-136 | quality flag | 126 | 64 | yes |
| 25-137 | checksum | 168 | 24 | no |
| 25-138 | quality flag | 36 | 61 | no |
| 25-139 | counter | 142 | 1 | yes |
| 25-140 | quality flag | 188 | 62 | yes |
| 25-141 | stamp | 138 | 33 | no |
| 25-142 | quality flag | 94 | 26 | yes |
| 25-143 | counter | 72 | 41 | no |
| 25-144 | checksum | 112 | 52 | no |
| 25-145 | counter | 21 | 49 | yes |
| 25-146 | counter | 162 | 4 | no |
| 25-147 | stamp | 8 | 45 | yes |
| 25-148 | source | 129 | 27 | no |
| 25-149 | source | 101 | 58 | no |
| 25-150 | checksum | 196 | 57 | no |
| 25-151 | stamp | 168 | 15 | yes |
| 25-152 | quality flag | 107 | 53 | yes |
| 25-153 | stamp | 111 | 36 | yes |
| 25-154 | quality flag | 129 | 45 | no |
| 25-155 | counter | 29 | 39 | yes |
| 25-156 | target | 49 | 42 | yes |
| 25-157 | target | 5 | 56 | no |
| 25-158 | stamp | 16 | 1 | no |
| 25-159 | source | 143 | 8 | no |
| 25-160 | quality flag | 113 | 57 | yes |
| 25-161 | counter | 70 | 61 | yes |
| 25-162 | checksum | 20 | 16 | no |
| 25-163 | quality flag | 61 | 45 | no |
| 25-164 | checksum | 65 | 9 | no |
| 25-165 | target | 42 | 9 | no |
| 25-166 | source | 162 | 26 | no |
| 25-167 | source | 139 | 4 | yes |
| 25-168 | checksum | 4 | 42 | yes |
| 25-169 | quality flag | 84 | 53 | yes |
| 25-170 | target | 160 | 64 | yes |
| 25-171 | quality flag | 81 | 7 | yes |
| 25-172 | target | 179 | 4 | no |
| 25-173 | target | 146 | 44 | no |
| 25-174 | counter | 89 | 24 | yes |
| 25-175 | source | 5 | 63 | yes |
| 25-176 | checksum | 124 | 3 | no |
| 25-177 | target | 43 | 39 | yes |
| 25-178 | checksum | 107 | 50 | yes |
| 25-179 | stamp | 103 | 57 | no |
| 25-180 | stamp | 43 | 36 | yes |
| 25-181 | checksum | 82 | 35 | yes |
| 25-182 | checksum | 37 | 45 | yes |
| 25-183 | quality flag | 72 | 19 | no |
| 25-184 | target | 58 | 10 | yes |
| 25-185 | checksum | 182 | 61 | yes |
| 25-186 | checksum | 185 | 58 | no |
| 25-187 | checksum | 9 | 33 | yes |
| 25-188 | stamp | 19 | 3 | no |
| 25-189 | counter | 170 | 14 | no |
| 25-190 | target | 3 | 7 | yes |
| 25-191 | counter | 65 | 60 | no |
| 25-192 | counter | 12 | 56 | yes |
| 25-193 | counter | 110 | 33 | yes |
| 25-194 | source | 54 | 9 | yes |
| 25-195 | quality flag | 115 | 30 | yes |
| 25-196 | source | 58 | 19 | yes |
| 25-197 | quality flag | 82 | 1 | no |
| 25-198 | quality flag | 199 | 28 | yes |
| 25-199 | quality flag | 171 | 10 | yes |
| 25-200 | target | 53 | 59 | yes |
| 25-201 | quality flag | 17 | 14 | yes |
| 25-202 | source | 135 | 40 | yes |
| 25-203 | counter | 111 | 24 | no |
| 25-204 | stamp | 157 | 39 | yes |
| 25-205 | checksum | 25 | 15 | yes |
| 25-206 | counter | 93 | 42 | no |
| 25-207 | quality flag | 195 | 26 | no |
| 25-208 | checksum | 93 | 13 | yes |
| 25-209 | target | 197 | 15 | no |
| 25-210 | target | 68 | 47 | yes |
| 25-211 | quality flag | 125 | 47 | yes |
| 25-212 | stamp | 114 | 14 | yes |
| 25-213 | target | 166 | 51 | no |
| 25-214 | stamp | 126 | 32 | yes |
| 25-215 | stamp | 174 | 53 | no |
| 25-216 | target | 94 | 21 | no |
| 25-217 | stamp | 17 | 13 | no |
| 25-218 | checksum | 18 | 20 | no |
| 25-219 | counter | 29 | 4 | yes |
| 25-220 | quality flag | 62 | 4 | no |
| 25-221 | counter | 190 | 38 | yes |
| 25-222 | counter | 20 | 58 | yes |
| 25-223 | counter | 28 | 27 | yes |
| 25-224 | counter | 73 | 52 | no |
| 25-225 | stamp | 164 | 32 | yes |
| 25-226 | checksum | 5 | 54 | no |
| 25-227 | quality flag | 29 | 54 | yes |
| 25-228 | target | 70 | 33 | yes |
| 25-229 | target | 22 | 52 | no |
| 25-230 | target | 136 | 40 | no |
| 25-231 | target | 70 | 55 | yes |
| 25-232 | quality flag | 17 | 35 | no |
| 25-233 | target | 9 | 14 | no |
| 25-234 | checksum | 133 | 11 | no |
| 25-235 | quality flag | 72 | 64 | yes |
| 25-236 | target | 169 | 41 | yes |
| 25-237 | target | 190 | 57 | yes |
| 25-238 | quality flag | 90 | 50 | no |
| 25-239 | quality flag | 17 | 50 | yes |
| 25-240 | target | 175 | 11 | no |
| 25-241 | source | 166 | 20 | yes |
| 25-242 | stamp | 122 | 3 | no |
| 25-243 | target | 158 | 18 | no |
| 25-244 | source | 1 | 62 | yes |
| 25-245 | counter | 146 | 55 | no |
| 25-246 | counter | 195 | 45 | yes |
| 25-247 | quality flag | 23 | 39 | no |
| 25-248 | quality flag | 18 | 28 | yes |
| 25-249 | counter | 117 | 12 | no |
| 25-250 | target | 25 | 14 | yes |
| 25-251 | stamp | 2 | 35 | no |
| 25-252 | target | 99 | 59 | no |
| 25-253 | checksum | 173 | 28 | no |
| 25-254 | quality flag | 75 | 9 | no |
| 25-255 | stamp | 182 | 4 | no |
| 25-256 | counter | 143 | 14 | yes |
| 25-257 | stamp | 190 | 60 | yes |
| 25-258 | stamp | 81 | 52 | yes |
| 25-259 | stamp | 36 | 7 | no |
| 25-260 | stamp | 1 | 15 | no |
| 25-261 | source | 102 | 28 | no |
| 25-262 | counter | 183 | 44 | yes |
| 25-263 | checksum | 60 | 43 | no |
| 25-264 | target | 50 | 12 | no |
| 25-265 | counter | 15 | 1 | no |
| 25-266 | quality flag | 87 | 39 | yes |
| 25-267 | source | 27 | 3 | no |
| 25-268 | checksum | 178 | 15 | yes |
| 25-269 | target | 153 | 45 | no |
| 25-270 | source | 5 | 61 | yes |
| 25-271 | counter | 68 | 39 | yes |
| 25-272 | quality flag | 153 | 44 | no |
| 25-273 | checksum | 121 | 11 | yes |
| 25-274 | checksum | 108 | 49 | yes |
| 25-275 | source | 24 | 4 | no |
| 25-276 | stamp | 92 | 56 | yes |
| 25-277 | counter | 101 | 55 | yes |
| 25-278 | counter | 49 | 13 | yes |
| 25-279 | counter | 157 | 50 | yes |
| 25-280 | counter | 20 | 28 | yes |
| 25-281 | quality flag | 121 | 8 | no |
| 25-282 | quality flag | 120 | 48 | no |
| 25-283 | quality flag | 65 | 39 | no |
| 25-284 | quality flag | 28 | 33 | yes |
| 25-285 | source | 127 | 8 | no |
| 25-286 | quality flag | 56 | 8 | no |
| 25-287 | quality flag | 53 | 60 | no |
| 25-288 | target | 117 | 24 | yes |
| 25-289 | counter | 156 | 4 | yes |
| 25-290 | source | 128 | 47 | yes |
| 25-291 | source | 52 | 12 | no |
| 25-292 | stamp | 69 | 51 | no |
| 25-293 | target | 160 | 27 | no |
| 25-294 | source | 93 | 4 | yes |
| 25-295 | stamp | 79 | 15 | no |
| 25-296 | target | 27 | 22 | no |
| 25-297 | source | 136 | 14 | no |
| 25-298 | source | 7 | 45 | yes |
| 25-299 | target | 16 | 43 | yes |
| 25-300 | source | 105 | 8 | no |
| 25-301 | quality flag | 75 | 8 | no |
| 25-302 | target | 102 | 62 | yes |
| 25-303 | quality flag | 16 | 37 | no |
| 25-304 | checksum | 43 | 37 | no |
| 25-305 | counter | 7 | 13 | no |
| 25-306 | checksum | 150 | 56 | yes |
| 25-307 | source | 101 | 57 | yes |
| 25-308 | quality flag | 140 | 38 | no |
| 25-309 | checksum | 98 | 53 | no |
| 25-310 | checksum | 58 | 46 | no |
| 25-311 | counter | 50 | 38 | no |
| 25-312 | counter | 43 | 39 | yes |
| 25-313 | source | 57 | 7 | no |
| 25-314 | quality flag | 94 | 53 | yes |
| 25-315 | quality flag | 152 | 20 | yes |
| 25-316 | target | 135 | 56 | no |
| 25-317 | stamp | 46 | 62 | no |
| 25-318 | quality flag | 181 | 49 | no |
| 25-319 | counter | 34 | 29 | no |
| 25-320 | target | 15 | 62 | yes |
| 25-321 | target | 91 | 35 | no |
| 25-322 | source | 134 | 11 | no |
| 25-323 | counter | 66 | 6 | yes |
| 25-324 | source | 51 | 24 | no |
| 25-325 | target | 63 | 10 | no |
| 25-326 | quality flag | 118 | 39 | no |
| 25-327 | source | 20 | 47 | no |
| 25-328 | stamp | 128 | 45 | yes |
| 25-329 | source | 55 | 31 | no |
| 25-330 | stamp | 136 | 2 | yes |
| 25-331 | source | 111 | 5 | no |
| 25-332 | source | 81 | 12 | yes |
| 25-333 | counter | 22 | 1 | yes |
| 25-334 | source | 105 | 27 | no |
| 25-335 | quality flag | 41 | 20 | no |
| 25-336 | stamp | 161 | 27 | no |
| 25-337 | checksum | 67 | 28 | yes |
| 25-338 | source | 100 | 60 | yes |
| 25-339 | counter | 43 | 21 | yes |
| 25-340 | stamp | 67 | 46 | yes |
| 25-341 | checksum | 97 | 49 | yes |
| 25-342 | source | 122 | 60 | no |
| 25-343 | stamp | 157 | 22 | no |
| 25-344 | counter | 136 | 33 | no |
| 25-345 | target | 61 | 22 | no |
| 25-346 | counter | 16 | 7 | yes |
| 25-347 | target | 89 | 21 | yes |
| 25-348 | checksum | 67 | 63 | no |
| 25-349 | quality flag | 194 | 40 | yes |
| 25-350 | target | 159 | 40 | yes |
| 25-351 | quality flag | 91 | 48 | yes |
| 25-352 | source | 60 | 14 | yes |
| 25-353 | checksum | 192 | 30 | yes |
| 25-354 | counter | 39 | 47 | yes |
| 25-355 | counter | 23 | 18 | no |
| 25-356 | target | 155 | 37 | yes |
| 25-357 | source | 43 | 28 | no |
| 25-358 | stamp | 194 | 45 | no |
| 25-359 | stamp | 160 | 61 | yes |
| 25-360 | target | 148 | 42 | yes |
| 25-361 | quality flag | 184 | 6 | no |
| 25-362 | source | 58 | 23 | yes |
| 25-363 | stamp | 49 | 55 | no |
| 25-364 | counter | 178 | 40 | no |
| 25-365 | target | 176 | 7 | no |
| 25-366 | checksum | 99 | 36 | no |
| 25-367 | source | 52 | 55 | yes |
| 25-368 | counter | 195 | 46 | yes |
| 25-369 | stamp | 31 | 16 | no |
| 25-370 | quality flag | 161 | 22 | no |
| 25-371 | source | 74 | 46 | yes |
| 25-372 | source | 165 | 47 | yes |
| 25-373 | counter | 25 | 63 | no |
| 25-374 | counter | 28 | 45 | yes |
| 25-375 | counter | 56 | 11 | no |
| 25-376 | stamp | 17 | 38 | no |
| 25-377 | target | 88 | 44 | yes |
| 25-378 | stamp | 124 | 40 | yes |
| 25-379 | counter | 130 | 26 | no |
| 25-380 | source | 178 | 64 | no |
| 25-381 | counter | 164 | 46 | no |
| 25-382 | checksum | 100 | 64 | yes |
| 25-383 | source | 12 | 5 | no |
| 25-384 | counter | 21 | 52 | yes |
| 25-385 | stamp | 89 | 29 | no |
| 25-386 | quality flag | 8 | 26 | yes |
| 25-387 | target | 181 | 28 | yes |
| 25-388 | source | 27 | 33 | yes |
| 25-389 | counter | 67 | 45 | no |
| 25-390 | quality flag | 78 | 50 | no |
| 25-391 | checksum | 100 | 61 | yes |
| 25-392 | stamp | 126 | 63 | yes |
| 25-393 | target | 115 | 33 | yes |
| 25-394 | quality flag | 110 | 1 | no |
| 25-395 | checksum | 12 | 63 | no |
| 25-396 | target | 165 | 12 | yes |
| 25-397 | counter | 75 | 64 | yes |
| 25-398 | counter | 170 | 25 | no |
| 25-399 | stamp | 122 | 22 | yes |
| 25-400 | target | 135 | 35 | yes |

## 3. Remarks
Messages that arrive twice are ignored.

**Liability.** The parties are liable without limit for intent and gross negligence and for injury to persons. In all other cases, liability is limited to damage that was foreseeable when this document was signed.

**Invalid provisions.** If one provision is or becomes invalid, the other provisions remain valid. The parties replace the invalid provision with a valid one that comes as close as possible to its economic purpose.

**Emergency plan.** An emergency plan is kept at the entrance of the site. It lists contact persons, shut-off points and assembly points. The plan is discussed with the local fire service before the equipment is used for the first time.

The table explains the fields of a message.
