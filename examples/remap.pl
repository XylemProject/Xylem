# xylem:job xylem:math.remap
# xylem:function remap_pl

sub remap_pl {
    my ($x, $in_min, $in_max, $out_min, $out_max) = @_;
    return ($x - $in_min) / ($in_max - $in_min) * ($out_max - $out_min) + $out_min;
}
