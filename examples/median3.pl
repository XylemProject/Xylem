# xylem:job xylem:math.median3
# xylem:function median3_pl

sub median3_pl {
    my ($x, $y, $z) = @_;
    if ($x > $y) {
        my $tmp = $x;
        $x = $y;
        $y = $tmp;
    }
    if ($y > $z) {
        my $tmp = $y;
        $y = $z;
        $z = $tmp;
    }
    if ($x > $y) {
        my $tmp = $x;
        $x = $y;
        $y = $tmp;
    }
    return $y;
}
