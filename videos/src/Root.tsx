import { Composition } from "remotion";
import { Vinheta } from "./Vinheta";

export const Root: React.FC = () => (
  <Composition id="Vinheta" component={Vinheta} durationInFrames={120} fps={30} width={1920} height={1080} />
);
