import { Link, useLocation, useNavigate } from "react-router-dom";
import { AppBar, BottomNavigation, BottomNavigationAction, Box, Paper, Toolbar, Typography, useMediaQuery, useTheme } from "@mui/material";
import DashboardOutlinedIcon from "@mui/icons-material/DashboardOutlined";
import FitnessCenterIcon from "@mui/icons-material/FitnessCenter";
import TrendingUpIcon from "@mui/icons-material/TrendingUp";
import CalendarMonthIcon from "@mui/icons-material/CalendarMonth";
import MonitorWeightOutlinedIcon from "@mui/icons-material/MonitorWeightOutlined";
import { BodyWeightSubMenu } from "@/app/layout/Header/SubMenus/BodyWeightSubMenu";
import { MeasurementsSubMenu } from "@/app/layout/Header/SubMenus/MeasurementsSubMenu";
import { TrainingSubMenu } from "@/app/layout/Header/SubMenus/TrainingSubMenu";
import { makeLink, WgerLink } from "@/core/lib/url";
import { useTranslation } from "react-i18next";

export const Header = () => {
    const { i18n } = useTranslation();
    const location = useLocation();
    const navigate = useNavigate();
    const theme = useTheme();
    const isMobile = useMediaQuery(theme.breakpoints.down("sm"));
    const lang = i18n.language || "fr";

    const items = [
        { label: "Accueil", icon: <DashboardOutlinedIcon />, value: `/${lang}/dashboard` },
        { label: "Séances", icon: <FitnessCenterIcon />, value: makeLink(WgerLink.ROUTINE_OVERVIEW, lang) },
        { label: "Progrès", icon: <TrendingUpIcon />, value: `/${lang}/progressions` },
        { label: "Calendrier", icon: <CalendarMonthIcon />, value: makeLink(WgerLink.CALENDAR, lang) },
        { label: "Poids", icon: <MonitorWeightOutlinedIcon />, value: makeLink(WgerLink.WEIGHT_OVERVIEW, lang) },
    ];

    const activeValue = items.find((item) => location.pathname.startsWith(item.value))?.value ?? items[0].value;

    return (
        <>
            <Box sx={{ display: { xs: "none", sm: "block" } }}>
                <AppBar position="static" elevation={0}>
                    <Toolbar>
                        <Typography variant="h6" component={Link} to={`/${lang}/dashboard`}
                            sx={{ mr: 3, color: "inherit", textDecoration: "none", fontWeight: 800, letterSpacing: ".08em" }}>
                            WGER TRAINING
                        </Typography>
                        <TrainingSubMenu />
                        <BodyWeightSubMenu />
                        <MeasurementsSubMenu />
                    </Toolbar>
                </AppBar>
            </Box>

            {isMobile && (
                <>
                    <Paper elevation={12} sx={{
                        position: "fixed", left: 0, right: 0, bottom: 0,
                        zIndex: theme.zIndex.appBar + 1,
                        borderTop: "1px solid", borderColor: "divider",
                        paddingBottom: "env(safe-area-inset-bottom)",
                    }}>
                        <BottomNavigation
                            showLabels
                            value={activeValue}
                            onChange={(_, value) => navigate(value)}
                            sx={{ height: 64, bgcolor: "background.paper" }}
                        >
                            {items.map((item) => (
                                <BottomNavigationAction
                                    key={item.value}
                                    label={item.label}
                                    value={item.value}
                                    icon={item.icon}
                                    sx={{ minWidth: 0, px: 0.5, "& .MuiBottomNavigationAction-label": { fontSize: "0.65rem" } }}
                                />
                            ))}
                        </BottomNavigation>
                    </Paper>
                </>
            )}
        </>
    );
};
