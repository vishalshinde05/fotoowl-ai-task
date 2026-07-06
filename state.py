from typing import TypedDict, List, Dict, Any, Optional


class PipelineState(TypedDict):
    
    user_prompt: str

    
    images: List[str]

    
    image_analysis: List[Dict[str, Any]]

    
    video_intent: Dict[str, Any]

    
    storyboard: List[Dict[str, Any]]

    
    remotion_script: str

    
    compile_error: Optional[str]

    
    retry_count: int


    output_video: str
