import { Button, LinearProgress, Stack, Typography } from "@mui/material";
import { useNavigate } from "react-router-dom";
import { useTranslation } from "react-i18next";
import { LoadingPlaceholder } from "@/core/ui/LoadingWidget/LoadingWidget";
import { useSkillsQuery, useUserSkillsQuery } from "@/components/Progressions/queries";
import { DashboardCard } from "./DashboardCard";

export const ProgressionsCard = () => {
    const { i18n } = useTranslation();
    const navigate = useNavigate();
    const skillsQ = useSkillsQuery();
    const userQ = useUserSkillsQuery();

    if (skillsQ.isLoading || userQ.isLoading) {
        return <LoadingPlaceholder />;
    }
    const lang = i18n.language || "fr";
    const rows = (userQ.data ?? []).map((u) => {
        const skill = skillsQ.data?.find((s) => s.id === u.skill);
        const step = skill?.steps.find((s) => s.id === u.currentStep);
        return skill ? { u, skill, step } : null;
    }).filter((r) => r !== null);

    return <DashboardCard
        title="Progrès"
        actions={<Button size="small" onClick={() => navigate(`/${lang}/progressions`)}>
            {rows.length ? "Voir les parcours" : "Choisir un parcours"}
        </Button>}
    >
        {rows.length === 0
            ? <Typography variant="body2">Aucun parcours commencé. Choisis une figure pour démarrer.</Typography>
            : <Stack spacing={1.5}>
                {rows.map(({ u, skill, step }) => (
                    <div key={u.id} onClick={() => navigate(`/${lang}/progressions/${skill.id}`)} style={{ cursor: "pointer" }}>
                        <Typography variant="body2" sx={{ fontWeight: 600 }}>{skill.name}</Typography>
                        <Typography variant="caption">
                            {u.completedAt ? "Terminé 🎉" : `Étape ${step?.order}/${skill.steps.length} · ${step?.name} · validation ${u.streak}/${u.advanceAfter}`}
                        </Typography>
                        <LinearProgress variant="determinate" sx={{ mt: 0.5 }}
                            value={u.completedAt ? 100 : ((step?.order ?? 1) - 1) / skill.steps.length * 100} />
                    </div>
                ))}
            </Stack>}
    </DashboardCard>;
};
