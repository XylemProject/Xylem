# xylem:job xylem:math.fade
# xylem:function fade_pl

sub fade_pl {
    my ($t) = @_;
    return $t * $t * $t * ($t * ($t * 6 - 15) + 10);
}
