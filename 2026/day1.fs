marker aoc2026day01

s" day01.input" 2constant infile-path
10 constant max-line-len
100 constant num-min
999 constant num-max

create fbuffer max-line-len 2 + allot
create freqs num-max num-min - cells allot

: nfreq-addr
  num-min - cells freqs +
;

: process-input ( fpath fpath-len -- )
  r/o open-file throw
  begin
    dup fbuffer max-line-len rot ( fid buff len fid )
  read-line throw while ( -- fid new-line-len)
    fbuffer swap s>number drop \ convert buffer to number
    nfreq-addr 1 swap +!       \ increment frequence for number
  repeat
  drop close-file throw
;

: clear-freqs
  num-max 1+ num-min do
    0 i nfreq-addr !
  loop
;

: aggregate-freqs ( agg init -- res )
  num-max 1+ num-min do
    i nfreq-addr @ 0<> if \ only aggregate non 0 counts
      over i nfreq-addr @ swap execute
    then
  loop nip
;

: id-with-freq ( freq -- id )
  num-max 1+ num-min do
    dup i nfreq-addr @
    = if
      drop i leave
    then
  loop
;

: init-part
  clear-freqs
  infile-path process-input
;

: part1
  init-part
  1 \ resulting product
  3 0 do
    ['] max 0 aggregate-freqs \ find max freq
    id-with-freq              \ find first id
    dup nfreq-addr 0 swap !   \ clear frequency
    *                         \ multiply ID with product
  loop
  ." Part 1: " . cr
;

: part2
  init-part
  1 \ resulting product
  3 0 do
    ['] min 999 aggregate-freqs \ find min freq
    id-with-freq                \ find first id
    dup nfreq-addr 0 swap !     \ clear frequency
    *                           \ multiply ID with product
  loop
  ." Part 2: " . cr
;

part1
part2
bye