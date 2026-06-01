{ lss:
    camera-only:true,
    How-image-to-bev:"The core idea behind our approach is to “lift” each image individually into a frustum of features for each camera, then “splat” all frustums into a rasterized bird’s-eyeview grid.",
    output.[detect,segment,map]=,detect,segment
    dataset:nuScenes,
    code running:中
}
{ BEVFormer:
    camera-only:true,
    How-image-to-bev:"先在车周围的 BEV 平面上划一张网格，每个格子放一个“查询点”，然后这些 BEV query 去多相机图像里找自己需要的信息，最后形成 BEV 特征。",
    output.[detect,segment,map]=,detect,segment
    dataset:nuScenes,
    code running:较难
}  