# xylem:job xylem:physics.circle_aabb
# xylem:function circle_aabb_pl

use List::Util ();

sub circle_aabb_pl {
    my ($cx, $cy, $cr, $ax, $ay, $aw, $ah) = @_;
    my $nearest_x = List::Util::min(List::Util::max($cx, $ax), $ax + $aw);
    my $nearest_y = List::Util::min(List::Util::max($cy, $ay), $ay + $ah);
    my $dx = $cx - $nearest_x;
    my $dy = $cy - $nearest_y;
    return $dx * $dx + $dy * $dy <= $cr * $cr;
}
