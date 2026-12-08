# xylem:job xylem:physics.aabb_overlap
# xylem:function aabb_overlap_pl

sub aabb_overlap_pl {
    my ($ax, $ay, $aw, $ah, $bx, $by, $bw, $bh) = @_;
    return $ax < $bx + $bw && $ax + $aw > $bx && $ay < $by + $bh && $ay + $ah > $by;
}
